
from blockchain import Blockchain
from block import Block
from time import time

blockchain = Blockchain()

blockchain.add_new_transaction({
    "sender": "Alice",
    "recipient": "Bob",
    "amount": 10
})

blockchain.add_new_transaction({
    "sender": "Bob",
    "recipient": "Charlie",
    "amount": 5
})

blockchain.add_new_transaction({
    "sender": "Charlie",
    "recipient": "Alice",
    "amount": 3
})

blockchain.add_new_transaction({
    "sender": "Genesis",
    "recipient": "Miner",
    "amount": 1
})

blockchain.mine()

for block in blockchain.chain:
    print("Block #{}".format(block.index))
    print("Timestamp:", block.timestamp)
    print("Transactions:", block.transactions)
    print("Proof:", block.proof)
    print("Previous Hash:", block.previous_hash)
    print("Hash:", block.hash)
    print()

print("Is Blockchain Valid:", blockchain.check_chain_validity())
