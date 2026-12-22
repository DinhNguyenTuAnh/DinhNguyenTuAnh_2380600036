
import hashlib
import json
from time import time

from block import Block


class Blockchain:
    difficulty = 2

    def __init__(self):
        self.unconfirmed_transactions = []
        self.chain = []
        self.create_genesis_block()

    def create_genesis_block(self):
        genesis_block = Block(
            1,
            time(),
            [],
            1,
            "0"
        )

        genesis_block.hash = genesis_block.compute_hash()
        self.chain.append(genesis_block)

    @property
    def last_block(self):
        return self.chain[-1]

    def proof_of_work(self, block):
        proof = 0

        while not self.valid_proof(block, proof):
            proof += 1

        return proof

    
    @staticmethod
    def valid_proof(block, proof):
        block_data = block.__dict__.copy()
        block_data["proof"] = proof
        block_data.pop("hash", None)

        block_string = json.dumps(
            block_data,
            sort_keys=True
        ).encode()

        block_hash = hashlib.sha256(block_string).hexdigest()

        return block_hash[:Blockchain.difficulty] == "0" * Blockchain.difficulty

    def add_new_transaction(self, transaction):
        self.unconfirmed_transactions.append(transaction)

    def add_new_block(self, block, proof):
        previous_hash = self.last_block.hash

        if previous_hash != block.previous_hash:
            return False

        if not self.valid_proof(block, proof):
            return False

        block.proof = proof
        block.hash = block.compute_hash()

        self.chain.append(block)
        return True

    def mine(self):
        if not self.unconfirmed_transactions:
            return False

        last_block = self.last_block

        new_block = Block(
            index=last_block.index + 1,
            timestamp=time(),
            transactions=self.unconfirmed_transactions.copy(),
            proof=0,
            previous_hash=last_block.hash
        )

        proof = self.proof_of_work(new_block)

        if self.add_new_block(new_block, proof):
            self.unconfirmed_transactions = []
            return new_block.index

        return False

    def check_chain_validity(self):
        previous_hash = "0"

        for block in self.chain:
            current_hash = block.compute_hash()

            if block.hash != current_hash:
                return False

            if block.previous_hash != previous_hash:
                return False

            if block.index > 1:
                if not self.valid_proof(block, block.proof):
                    return False

            previous_hash = block.hash

        return True
