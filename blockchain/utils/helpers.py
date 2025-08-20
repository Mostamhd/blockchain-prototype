import json
from typing import Any, Dict, Union

import jsonpickle
from eth_utils import keccak


class BlockchainUtils:
    """Utility functions for the blockchain system."""

    @staticmethod
    def hash(data: Union[Dict[str, Any], str, bytes]) -> bytes:
        """
        Hash data using keccak.
        
        """
        if isinstance(data, dict):
            data_string = json.dumps(data, sort_keys=True)
            data_bytes = data_string.encode("utf-8")
        elif isinstance(data, str):
            data_bytes = data.encode("utf-8")
        elif isinstance(data, bytes):
            data_bytes = data
        else:
            raise TypeError("Data must be a dict, string, or bytes")
            
        return keccak(data_bytes)

    @staticmethod
    def encode(obj: Any) -> str:
        """
        Encode an object using jsonpickle.
        """
        return jsonpickle.encode(obj, unpicklable=True, keys=True)

    @staticmethod
    def decode(encoded_obj: str) -> Any:
        """
        Decode an object using jsonpickle.
        
        """
        if not isinstance(encoded_obj, str):
            raise TypeError("Encoded object must be a string")
            
        return jsonpickle.decode(encoded_obj, keys=True)