
from blockchain import get_transaction

tx_hash = "0x3a1bc92e040c58ba1eaff22e1f16ca5772cbe37b535a2052f157ef576696e7c7"

try:
    result = get_transaction(tx_hash)

    for key, value in result.items():
        print(f"{key}: {value}")

except Exception as error:
    print("Transaction retrieval failed:", repr(error))






# from blockchain import connect_to_ethereum, get_transaction

# try:
#     web3 = connect_to_ethereum()
#     print("success")
#     print("Latest Block:", web3.eth.block_number)

# except Exception as error:
#     print("Connection Failed: ", error)

# tx_hash = "0x3a1bc92e040c58ba1eaff22e1f16ca5772cbe37b535a2052f157ef576696e7c7"
# try:
#     web3 = connect_to_ethereum()
#     receipt = web3.eth.get_transaction_receipt(tx_hash)

#     print("Gas used:", receipt["gasUsed"])
#     print("Effective gas price:", receipt["effectiveGasPrice"])
#     print("Status:", receipt["status"])
#     print("Gas used:", receipt["gasUsed"])

# except Exception as error:
#     print("Error:", repr(error))

# try:
#     web3 = connect_to_ethereum()
#     receipt = web3.eth.get_transaction_receipt(tx_hash)

#     print("Receipt fields:")

#     for key in receipt.keys():
#         print(key)

# except Exception as error:
#     print("Error:", error)

# try:
#     web3 = connect_to_ethereum()
#     receipt = web3.eth.get_transaction_receipt(tx_hash)
#     print("Transaction receipt:")
#     print(receipt)

# except Exception as error:
#     print("Error:", error)
# results = get_transaction(tx_hash)
#     for key, value in results.items():
#         print(f"{key}: {value}")
# except Exception as error:
#     print("transaction retrieval failed", error)
