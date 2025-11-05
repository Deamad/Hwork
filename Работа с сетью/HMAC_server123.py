import asyncio
import websockets
import hashlib
import sys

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

async def serve(websocket):
    shared_key = "supersecret"
    access_granted = "Access granted!"
    access_denied = "Access denied!"
    greeting = "Please send comma-separated: message,hmac"

    await websocket.send(greeting)
    print("Server waiting for client data...")

    try:
        client_data = await websocket.recv()
        client_message, client_hmac = client_data.split(",", 1)

        print(f"Received message: '{client_message}', HMAC: '{client_hmac}'")
        server_hmac = hmac_sha256(client_message, shared_key)
        print(f"Server HMAC: '{server_hmac}'")

        if client_hmac == server_hmac:
            print("→ Authentication SUCCESS")
            await websocket.send(access_granted)
        else:
            print("→ Authentication FAILED")
            await websocket.send(access_denied)
    except Exception as e:
        print(f"Error: {e}")
        await websocket.send(access_denied)

async def main():
    print("Server started on ws://localhost:1234")
    async with websockets.serve(serve, "localhost", 1234):
        try:
            while True:
                await asyncio.sleep(3600)
        except asyncio.CancelledError:
            print("Server shutting down...")
            sys.exit(0)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Server stopped by user.")
    except Exception as e:
        print(f"Unexpected error: {e}")
