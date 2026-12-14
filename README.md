# ChainCheck – Blockchain Transaction Analyser

A python app to quickly help  an  auditor to quickly inspect a blockchain transaction and extract relevant information for audit investigation

## Overview

ChainCheck is a lightweight Python application designed to retrieve, inspect and analyse Ethereum blockchain transactions.

The application allows users to enter an Ethereum transaction hash and retrieve relevant on-chain information, presenting it in a structured and readable format.

The project explores how blockchain data can support digital-asset auditing, transaction verification and assurance procedures.

## Problem Statement

Auditing digital assets requires examining blockchain transactions and extracting relevant information to support audit investigations.

Manually navigating blockchain explorers and interpreting transaction data can be time-consuming.

ChainCheck aims to simplify this process by providing a single interface where users can retrieve and inspect transaction details

## Objectives

* Retrieve Ethereum transaction information using a transaction hash.

* Identify transaction sender and recipient addresses.

* Retrieve transaction value and execution status.

* Display block information and transaction timestamps.

* Calculate and display transaction fees.

* Present blockchain information in an audit-friendly format.
  
## Key Features

### Transaction Lookup

Accept an Ethereum transaction hash and retrieve its associated transaction information.

### Transaction Details

* Transaction hash
  
* Sender address
* Recipient address
* Block number
* Transaction value (ETH)
* Gas limit
* Gas used
* Effective gas price
* Transaction fee
* Execution status
* Contract address (where applicable)
  
### Audit Observations

Present basic observations based on retrieved blockchain data.

The application will distinguish between information that can be established directly from on-chain data and matters requiring additional audit evidence.Also the app can validates transaction hashes and displays user-friendly errors for invalid or unavailable transactions.

* Transaction execution status.
* Transaction inclusion in a block.
* Gas consumption compared with the gas limit.
* Identification of smart contract creation.
* Matters requiring independent audit verification.

## Technology Stack

### Programming Language

* Web3.py – Ethereum blockchain interaction.
* Alchemy – Ethereum RPC provider.
* python-dotenv – Environment variable management.
* Python
* Streamlit
* Ethereum Mainnet

## Application Scope

The initial version focuses exclusively on Ethereum transaction inspection.

### In Scope

* Ethereum transaction lookup.

* Retrieval of transaction and receipt data.

* Transaction status verification.

* Transaction fee calculation.

* Structured presentation of transaction information.

* Basic audit-oriented observations.

### Out of Scope

* Smart-contract vulnerability scanning.

* Wallet ownership verification.

* Automated fraud detection.

* Multi-chain transaction analysis.

* Full digital-asset audit procedures.

* Automated audit opinions.

### Audit Considerations

Blockchain transaction data provides evidence of activity recorded on the blockchain.

However, on-chain information alone does not establish:

* The legal ownership of a wallet.

* Whether a transaction was authorised by the relevant entity.

* Whether the transaction was correctly recorded in accounting records.

* Whether the underlying business transaction was legitimate.

These matters require additional evidence and audit procedures.

## Project Structure

The proposed project structure:

chaincheck/
│
├── app.py
├── blockchain.py
├── requirements.txt
├── README.md
│__ .gitignore
└── .env



## Getting Started

Prerequisites :

* Python 3.10 or later.

* An Ethereum JSON-RPC endpoint.

* pip package manager.

## Installation

* Clone the repository

* Create a virtual environment:

python -m venv venv

* Activate the environment:

Windows:

venv\Scripts\activate

macOS/Linux:

source venv/bin/activate

* Install dependencies:

pip install -r requirements.txt

* Configuration

Configure your Ethereum JSON-RPC endpoint using an environment variable.

ETHEREUM_RPC_URL=your_rpc_endpoint

Do not commit API keys, credentials or private configuration files to GitHub.

Run the Application:

streamlit run app.py

## Learning Outcomes

This project explores:

* Ethereum transaction structures.

* Blockchain data retrieval.

* Ethereum JSON-RPC communication.

* Transaction execution and gas fees.

* Python-based blockchain analysis.

* Digital-asset audit considerations.

Disclaimer

ChainCheck is an educational project intended to demonstrate blockchain transaction inspection.

It is not a substitute for professional audit procedures, independent verification or formal assurance engagements.

## Future Improvements

Potential future enhancements include:

* Transaction history analysis.

* ERC-20 token transfer inspection.

* Wallet activity summaries.

* Transaction reconciliation.

* Exportable transaction reports.

* Additional blockchain network support.

Project: ChainCheck
Category: Blockchain Analytics / Digital-Asset Assurance
Language: Python
Network: Ethereum Mainnet
