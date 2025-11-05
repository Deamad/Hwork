import asyncio
import websockets
import hashlib

def hmac_sha256(message: str, key: str) -> str:
    blocksize = 64
    key_bytes = key.encode('utf-8')
    if len(key_bytes) > blocksize:
        key_bytes = hashlib.sha256(key_bytes).digest()
    key_bytes = key_bytes.ljust(blocksize, b'\0')
    ipad = bytes((x ^ 0x36) for x in range(256))
    opad = bytes((x ^ 0x5C) for x in range(256))
    k_xor_ipad = key_bytes.translate(ipad)
    inner_hash = hashlib.sha256(k_xor_ipad + message.encode('utf-8')).digest()
    k_xor_opad = key_bytes.translate(opad)
    final_hash = hashlib.sha256(k_xor_opad + inner_hash).hexdigest()
    return final_hash

async def try_auth(uri: str):
    try:
        async with websockets.connect(uri) as websocket:
            print("Connected to server.")
            
            try:
                welcome_message = await websocket.recv()
                print(f"Server answered: {welcome_message}")
            except Exception as e:
                print(f"Failed to receive greeting: {e}")
                return

            shared_key = "supersecret"
            message = "Привет Deamad"
            message_hmac = hmac_sha256(message, shared_key)
            client_data = f"{message},{message_hmac}"

            print(f"Sending: {client_data}")
            await websocket.send(client_data)

            try:
                answer = await websocket.recv()
                print(f"Server response: {answer}")
            except Exception as e:
                print(f"Failed to receive response: {e}")


    except websockets.exceptions.InvalidURI as e:
        print(f"Invalid URI: {e}")
    except ConnectionRefusedError:
        print("Could not connect to server. Is it running on port 1234?")
    except websockets.exceptions.ConnectionClosed as e:
        print(f"Connection closed unexpectedly: {e}")
    except Exception as e:
        print(f"Unexpected error: {type(e).__name__}: {e}")

if __name__ == "__main__":
    asyncio.run(try_auth('ws://localhost:1234'))
