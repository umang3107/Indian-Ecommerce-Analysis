import pandas as pd
import numpy as np

def clean_data(raw_df):
    df = raw_df.copy()
    raw_df = df.copy()

    original_rows = len(df)

    cleaning_log = {}

    def log_issue(name, condition):
        cleaning_log[name] = int(condition.sum())

    #Step 7 — Remove whitespace and duplicate records

    # Remove extra whitespace
    for col in df.select_dtypes(include=['object', 'string']).columns:
        df[col] = df[col].astype('string').str.strip()
        df[col] = df[col].replace('', pd.NA)

    # Remove exact duplicates
    log_issue('Exact duplicates', df.duplicated())

    df = df.drop_duplicates()

    # Remove missing transaction IDs
    log_issue(
        'Missing transaction IDs',
        df['transaction_id'].isna()
    )

    df = df.dropna(subset=['transaction_id'])

    # Standardize transaction IDs
    df['transaction_id'] = df['transaction_id'].str.upper()
    df['product_id'] = df['product_id'].str.upper()

    # Handle conflicting transaction IDs
    conflicts = df['transaction_id'].duplicated(keep=False)

    log_issue('Conflicting transaction IDs', conflicts)

    df = df.loc[~conflicts].copy()

    print("Remaining Records:", len(df))

    #Step 8 — Standardize categorical columns

    category_cols = [
        'product_category',
        'sub_category',
        'payment_mode',
        'order_status',
        'return_reason',
        'customer_segment',
        'device_type',
        'browser_type',
        'loyalty_member'
    ]

    for col in category_cols:
        df[col] = (
            df[col].astype('string')
            .str.strip()
            .str.title()
        )

    df['payment_mode'] = df['payment_mode'].replace({
        'Cod': 'COD',
        'Upi': 'UPI'
    })

    # Handle missing categorical values
    for col in category_cols:

        if col != 'return_reason':

            log_issue(
                f'Missing {col}',
                df[col].isna()
            )

            df[col] = df[col].fillna('Unknown')

    df['payment_mode'].value_counts()

    #Step 9 — Convert numerical and boolean columns

    numeric_cols = [
        'user_id',
        'product_price',
        'discount_percent',
        'final_price',
        'quantity',
        'delivery_days',
        'seller_rating',
        'customer_rating',
        'gst_amount',
        'shipping_cost',
        'refund_amount',
        'session_duration_min'
    ]

    for col in numeric_cols:
        df[col] = pd.to_numeric(
            df[col],
            errors='coerce'
        ).astype(float)

    binary_mapping = {
        'yes': 1,
        'no': 0,
        'true': 1,
        'false': 0,
        '1': 1,
        '0': 0,
        '1.0': 1,
        '0.0': 0
    }

    for col in ['return_flag', 'has_reviews']:

        df[col] = (
            df[col].astype('string')
            .str.lower()
            .map(binary_mapping)
            .astype('Int8')
        )

    #Step 10 — Clean invalid user IDs and quantities

    invalid_user = (
        (df['user_id'] <= 0) |
        (df['user_id'] % 1 != 0)
    )

    log_issue('Invalid User IDs', invalid_user)

    df.loc[invalid_user, 'user_id'] = np.nan

    df['user_id'] = df['user_id'].astype('Int64')

    invalid_quantity = (
        (df['quantity'] <= 0) |
        (df['quantity'] % 1 != 0)
    )

    log_issue('Invalid Quantities', invalid_quantity)

    df.loc[invalid_quantity, 'quantity'] = np.nan

    #Step 11 — Clean product prices

    # Flag extreme product prices
    df['extreme_price_flag'] = (
        df['product_price'] > 50000
    )

    # Identify invalid product prices
    invalid_price = df['product_price'] <= 0

    log_issue('Invalid Product Prices', invalid_price)

    df.loc[invalid_price, 'product_price'] = np.nan

    log_issue(
        'Missing Product Prices',
        df['product_price'].isna()
    )

    # Fill missing prices using category median
    df['product_price'] = df['product_price'].fillna(
        df.groupby('product_category')['product_price']
        .transform('median')
    )

    df['product_price'].describe()

    #Step 12 — Correct invalid discounts

    df['invalid_discount_flag'] = (
        (df['discount_percent'] < 0) |
        (df['discount_percent'] > 100)
    )

    log_issue(
        'Invalid Discounts',
        df['invalid_discount_flag']
    )

    df.loc[
        df['invalid_discount_flag'],
        'discount_percent'
    ] = np.nan

    # Replace missing discounts with category median
    df['discount_percent'] = df['discount_percent'].fillna(
        df.groupby('product_category')['discount_percent']
        .transform('median')
    )

    df['discount_percent'].describe()

    #Step 13 — Recalculate final price

    correct_price = (
        df['product_price'] *
        (1 - df['discount_percent'] / 100)
    )

    df['price_mismatch_flag'] = (
        (df['final_price'] - correct_price).abs() > 0.01
    ) | df['final_price'].isna()

    log_issue(
        'Final Prices Corrected',
        df['price_mismatch_flag']
    )

    df['final_price'] = correct_price.round(2)

    print("Negative Final Prices:",
          (df['final_price'] < 0).sum())

    #Step 14 — Convert date columns

    date_cols = [
        'transaction_date',
        'delivery_date',
        'return_date'
    ]

    for col in date_cols:

        values = df[col].astype('string')

        iso = values.str.match(
            r'^\d{4}-\d{2}-\d{2}',
            na=False
        )

        parsed = pd.Series(
            pd.NaT,
            index=df.index,
            dtype='datetime64[ns]'
        )

        parsed.loc[iso] = pd.to_datetime(
            values.loc[iso],
            format='ISO8601',
            errors='coerce'
        )

        parsed.loc[~iso] = pd.to_datetime(
            values.loc[~iso],
            format='mixed',
            dayfirst=True,
            errors='coerce'
        )

        log_issue(
            f'Invalid {col}',
            values.notna() & parsed.isna()
        )

        df[col] = parsed

    invalid_transaction_date = (
        (df['transaction_date'] < '2022-01-01') |
        (df['transaction_date'] >= '2025-01-01')
    )

    log_issue(
        'Transaction Dates Outside Range',
        invalid_transaction_date
    )

    df.loc[
        invalid_transaction_date,
        'transaction_date'
    ] = pd.NaT

    df[date_cols].head()

    #Step 15 — Clean delivery dates and delivery days

    df['invalid_delivery_flag'] = (
        df['delivery_date'] < df['transaction_date']
    )

    log_issue(
        'Delivery Before Transaction',
        df['invalid_delivery_flag']
    )

    df.loc[
        df['invalid_delivery_flag'],
        'delivery_date'
    ] = pd.NaT

    correct_days = (
        df['delivery_date'] -
        df['transaction_date']
    ).dt.days

    log_issue(
        'Delivery Days Mismatch',
        df['delivery_days'].notna() &
        correct_days.notna() &
        (df['delivery_days'] != correct_days)
    )

    df['delivery_days'] = correct_days

    df['extreme_delivery_flag'] = (
        df['delivery_days'] > 30
    )

    df['delivery_days'].describe()

    #Step 16 — Clean return information

    returned = df['return_flag'].eq(1).fillna(False)

    not_returned = df['return_flag'].eq(0).fillna(False)

    # Identify conflicting order statuses
    df['return_status_conflict'] = (
        (returned & df['order_status'].ne('Returned')) |
        (not_returned & df['order_status'].eq('Returned'))
    )

    log_issue(
        'Return Status Conflicts',
        df['return_status_conflict']
    )

    # Identify inconsistent return details
    log_issue(
        'Return Reason Mismatch',
        not_returned & df['return_reason'].notna()
    )

    log_issue(
        'Return Date Mismatch',
        not_returned & df['return_date'].notna()
    )

    # Clean return information
    df.loc[not_returned, 'return_reason'] = pd.NA
    df.loc[not_returned, 'return_date'] = pd.NaT

    df.loc[
        returned & df['return_reason'].isna(),
        'return_reason'
    ] = 'Unknown'

    # Validate return dates
    invalid_return = (
        (df['return_date'] < df['transaction_date']) |
        (df['return_date'] < df['delivery_date'])
    )

    log_issue('Invalid Return Dates', invalid_return)

    df.loc[invalid_return, 'return_date'] = pd.NaT

    df['return_flag'].value_counts()

    #Step 17 — Handle missing seller and customer ratings

    for col in ['seller_rating', 'customer_rating']:

        invalid_rating = (
            (df[col] < 1) |
            (df[col] > 5)
        )

        log_issue(f'Invalid {col}', invalid_rating)

        df.loc[invalid_rating, col] = np.nan

        # Preserve observed ratings for correlation
        df[col + '_observed'] = df[col]

        log_issue(
            f'Missing {col}',
            df[col].isna()
        )

        # Fill with category median
        df[col] = df[col].fillna(
            df.groupby('product_category')[col]
            .transform('median')
        )

    df[['seller_rating', 'customer_rating']].isnull().sum()

    #Step 18 — Standardize state names

    state_mapping = {
        'MAHARASHTRA': 'MH',
        'DELHI': 'DL',
        'KARNATAKA': 'KA',
        'TAMIL NADU': 'TN',
        'GUJARAT': 'GJ',
        'ANDHRA PRADESH': 'AP',
        'UTTAR PRADESH': 'UP',
        'WEST BENGAL': 'WB',
        'HARYANA': 'HR',
        'PUNJAB': 'PN',
        'PB': 'PN',
        'RAJASTHAN': 'RJ',
        'MADHYA PRADESH': 'MP'
    }

    for col in ['buyer_state', 'seller_state']:

        df[col] = (
            df[col].astype('string')
            .str.strip()
            .str.upper()
            .replace(state_mapping)
            .fillna('UNKNOWN')
        )

    df['buyer_state'].value_counts()

    #Step 19 — Clean GST amounts

    df['zero_gst_flag'] = df['gst_amount'].eq(0)

    df['negative_gst_flag'] = (
        df['gst_amount'] < 0
    )

    log_issue('Zero GST', df['zero_gst_flag'])

    log_issue(
        'Negative GST',
        df['negative_gst_flag']
    )

    df.loc[
        df['negative_gst_flag'],
        'gst_amount'
    ] = np.nan

    #Step 20 — Clean shipping costs

    df['negative_shipping_flag'] = (
        df['shipping_cost'] < 0
    )

    invalid_shipping = (
        (df['shipping_cost'] < 0) |
        (df['shipping_cost'] > 500)
    )

    log_issue(
        'Invalid Shipping Costs',
        invalid_shipping
    )

    df.loc[
        invalid_shipping,
        'shipping_cost'
    ] = np.nan

    df['shipping_cost'].describe()

    #Step 21 — Correct refund amounts

    expected_refund = (
        df['final_price'] *
        df['quantity']
    ).round(2)

    refund_mismatch = returned & (
        df['refund_amount'].isna() |
        (
            (df['refund_amount'] - expected_refund)
            .abs() > 0.01
        )
    )

    log_issue(
        'Refund Amount Corrections',
        refund_mismatch
    )

    df.loc[returned, 'refund_amount'] = (
        expected_refund.loc[returned]
    )

    df.loc[not_returned, 'refund_amount'] = np.nan

    #Step 22 — Handle session duration outliers

    df['extreme_session_flag'] = (
        df['session_duration_min'] > 600
    )

    log_issue(
        'Extreme Session Duration',
        df['extreme_session_flag']
    )

    invalid_session = df['session_duration_min'] < 0

    log_issue(
        'Negative Session Duration',
        invalid_session
    )

    df.loc[
        invalid_session,
        'session_duration_min'
    ] = np.nan

    df['session_duration_min'].describe()
    return df, cleaning_log
