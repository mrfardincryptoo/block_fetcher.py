def get_mock_block_details(block_number):
    return {
        "blockNumber": block_number,
        "miner": "0x987...abc",
        "txCount": 145,
        "status": "Finalized"
    }

print(get_mock_block_details(20150400))
