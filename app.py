import streamlit as st
from blockchain import get_transaction


def configure_page():
    st.set_page_config(page_title="ChainCheck", page_icon="🔗", layout="centered")


def display_header():
    st.title("🔗 ChainCheck")
    st.subheader("Blockchain Transaction Analyser")
    st.write(
        "Inspect Ethereum transactions and retrieve "
        "relevant information for audit analysis."
    )


def get_transaction_hash():
    return st.text_input(
        "Ethereum Transaction Hash", placeholder="Paste your transaction hash here"
    )


# audit observation function
def generate_audit_observations(result):
    observations = []

    if result["status"] == "Successful":
        observations.append("PASS: Transaction execution completed successfully.")
    else:
        observations.append("FLAG: Transaction execution failed.")

    if result["block_number"] is not None:
        observations.append(
            f"PASS: Transaction was included in block {result['block_number']}."
        )

    if result["gas_used"] <= result["gas_limit"]:
        observations.append(
            f"PASS: Gas consumption ({result['gas_used']}) "
            f"did not exceed the gas limit ({result['gas_limit']})."
        )
    else:
        observations.append("FLAG: Gas consumption exceeds the transaction gas limit.")

    if result["to"] is not None:
        observations.append("INFO: Transaction has a recorded recipient address.")
    else:
        observations.append("INFO: Transaction created a smart contract.")

    observations.append(
        "REVIEW: Wallet ownership and transaction authorisation "
        "have not been independently verified."
    )

    observations.append(
        "REVIEW: The underlying business purpose and accounting "
        "treatment have not been independently verified."
    )

    return observations


def display_transaction_results(result):
    st.success("Transaction retrieved successfully!")
    st.subheader("Transaction Details")
    st.write("**Contract Address:**", result["contract_address"])

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Transaction Status", result["status"])
        st.metric("ETH Transferred", result["value_eth"])

    with col2:
        st.metric("Block Number", result["block_number"])
        st.metric("Gas Used", result["gas_used"])

    st.subheader("Transaction Information")
    st.write("**Transaction Hash:**", result["transaction_hash"])
    st.write("**From:**", result["from"])
    st.write("**To:**", result["to"])
    st.write("**Gas Limit:**", result["gas_limit"])
    st.write("**Gas Price (Gwei):**", result["gas_price_gwei"])
    st.write("**Transaction Fee (ETH):**", result["transaction_fee_eth"])

    st.subheader("Audit Observations")

    observations = generate_audit_observations(result)

    for observation in observations:
        st.write(observation)


# input validation
def is_valid_transaction_hash(tx_hash):
    if not tx_hash:
        return False

    if not tx_hash.startswith("0x"):
        return False

    if len(tx_hash) != 66:
        return False

    try:
        int(tx_hash[2:], 16)
        return True
    except ValueError:
        return False


def analyse_transaction(tx_hash):
    if not tx_hash:
        st.warning("Please enter a transaction hash.")
        return

    tx_hash = tx_hash.strip()

    if not is_valid_transaction_hash(tx_hash):
        st.error(
            "Invalid transaction hash. "
            "Please enter a valid 66-character Ethereum transaction hash "
            "starting with 0x."
        )
        return

    try:
        with st.spinner("Retrieving transaction from Ethereum..."):
            result = get_transaction(tx_hash)

        display_transaction_results(result)

    except Exception:
        st.error(
            "Unable to retrieve this transaction. "
            "Please check the hash and try again."
        )


def main():
    configure_page()
    display_header()
    tx_hash = get_transaction_hash()

    if st.button("Analyse Transaction"):
        analyse_transaction(tx_hash)


if __name__ == "__main__":
    main()
