import re
class Web3Engine:
    @staticmethod
    def validate_evm_address(address: str) -> bool: return bool(re.match(r"^0x[a-fA-F0-9]{40}$", address))
    @staticmethod
    def mask_credentials(data: str) -> str: return f"{data[:6]}...{data[-6:]}" if len(data) > 12 else "********"
