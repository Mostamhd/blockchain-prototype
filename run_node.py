import argparse
import logging
import signal
import sys
import time

from blockchain.node.node import Node
from blockchain.utils.logger import logger

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

def signal_handler(sig, frame):
    """Handle shutdown signals gracefully."""
    logger.info("Received shutdown signal. Stopping node...")
    sys.exit(0)

def main():
    """Main function to run the blockchain node."""
    parser = argparse.ArgumentParser(
        description="Run blockchain node.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python run_node.py --ip=0.0.0.0 --node_port=9010 --api_port=9050
  python run_node.py --ip=localhost --node_port=9010 --api_port=9050 --key_file=./keys/genesis_private_key.txt
        """
    )
    
    parser.add_argument(
        "--ip",
        required=True,
        type=str,
        help="The node IP address. Use 0.0.0.0 in Docker, and localhost for native.",
    )
    parser.add_argument(
        "--node_port",
        required=True,
        type=int,
        help="The port used for P2P communication between nodes.",
    )
    parser.add_argument(
        "--api_port",
        required=True,
        type=int,
        help="Port on which the Node API runs.",
    )
    parser.add_argument(
        "--key_file",
        required=False,
        type=str,
        default=None,
        help="The path to the key file of the node (optional).",
    )
    
    args = parser.parse_args()
    
    # Validate ports
    if not (1 <= args.node_port <= 65535):
        logger.error(f"Invalid node port: {args.node_port}. Port must be between 1 and 65535.")
        sys.exit(1)
        
    if not (1 <= args.api_port <= 65535):
        logger.error(f"Invalid API port: {args.api_port}. Port must be between 1 and 65535.")
        sys.exit(1)
    
    # Set up signal handlers for graceful shutdown
    signal.signal(signal.SIGINT, signal_handler)
    signal.signal(signal.SIGTERM, signal_handler)
    
    try:
        logger.info(f"Starting blockchain node on {args.ip}:{args.node_port} with API on port {args.api_port}")
        
        if args.key_file:
            logger.info(f"Using key file: {args.key_file}")
            
        # Initialize the node
        node = Node(args.ip, args.node_port, args.api_port, args.key_file)
        
        logger.info("Node started successfully. Press Ctrl+C to stop.")
        
        # Keep the node running
        while True:
            time.sleep(1)
            
    except KeyboardInterrupt:
        logger.info("Received interrupt signal. Shutting down...")
    except Exception as e:
        logger.error(f"Error running node: {e}")
        sys.exit(1)
    finally:
        logger.info("Node stopped.")

if __name__ == "__main__":
    main()
