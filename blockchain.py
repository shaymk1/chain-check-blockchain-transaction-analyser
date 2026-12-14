import os
from dotenv import load_dotenv
from web3 import Web3

# load environmenta variables
load_dotenv()

# Retrieve Ethereum RPC endpoint
RPC_URL = os.getenv("ETHEREUM_RPC_URL")


def connect_to_ethereum():
    """Establishing a connection to the ethereum Mainnet"""
    if not RPC_URL:
        raise ValueError("ETHEREUM RPC URL NOT CONFIGURED")
    web3 = Web3(Web3.HTTPProvider(RPC_URL))
    if web3.is_connected:
        return web3
    raise ConnectionError("Unable to connect to Ethereum Mainnet")


def get_transaction(tx_hash):
    """Retrieve transaction details from Ethereum."""

    web3 = connect_to_ethereum()

    transaction = web3.eth.get_transaction(tx_hash)
    receipt = web3.eth.get_transaction_receipt(tx_hash)

    transaction_data = {
        "transaction_hash": transaction["hash"].hex(),
        "from": transaction["from"],
        "to": transaction["to"],
        "value_eth": float(web3.from_wei(transaction["value"], "ether")),
        "block_number": transaction["blockNumber"],
        "gas_limit": transaction["gas"],
        "gas_used": receipt["gasUsed"],
        "gas_price_gwei": float(web3.from_wei(receipt["effectiveGasPrice"], "gwei")),
        "transaction_fee_eth": float(
            web3.from_wei(receipt["gasUsed"] * receipt["effectiveGasPrice"], "ether")
        ),
        "status": "Successful" if receipt["status"] == 1 else "Failed",
        "contract_address": receipt["contractAddress"],
    }

    return transaction_data


# def get_transaction(tx_hash):
#     """Retrieve transaction details from Ethereum."""
#     web3 = connect_to_ethereum()
#     transaction = web3.eth.get_transaction(tx_hash)
#     receipt = web3.eth.get_transaction_receipt(tx_hash)
#     transaction_data = {
#         "transaction_hash": transaction["hash"].hex(),
#         "from": transaction["from"],
#         "to": transaction["to"],
#         "value_eth": web3.from_wei(transaction["value"], "ether"),
#         "block_number": transaction["blockNumber"],
#         "gas_limit": transaction["gas"],
#         "gas_used": transaction["gasUsed"],
#         "gas_price_gwei": web3.from_wei(transaction["gasPrice"], "gwei"),
#         "transaction_fee_eth": web3.from_wei(
#             receipt["gasUsed"] * receipt["effectiveGasPrice"], "ether"
#         ),
#         "status": "Successful" if receipt["status"] == 1 else "failed",
#     }
#     return transaction_data
