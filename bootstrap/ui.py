"""Fixed destination TCP relay for the optional development UI."""

import asyncio, sys


async def transfer(reader, writer):
    try:
        while data := await reader.read(65536):
            writer.write(data)
            await writer.drain()
    finally:
        writer.close()


async def relay(reader, writer):
    incoming, outgoing = await asyncio.open_connection("server", int(sys.argv[1]))
    await asyncio.gather(transfer(reader, outgoing), transfer(incoming, writer))


async def main():
    server = await asyncio.start_server(relay, "0.0.0.0", 8080)
    await server.serve_forever()


asyncio.run(main())
