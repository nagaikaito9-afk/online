import asyncio
import websockets
import json

# 接続中の全プレイヤーを管理
clients = set()

async def handler(websocket):
    # 参加
    clients.add(websocket)
    try:
        async for message in websocket:
            # 誰かからデータが届いたら、自分以外の全員に転送
            for client in clients:
                if client != websocket:
                    await client.send(message)
    except:
        pass
    finally:
        # 退出
        clients.remove(websocket)

async def main():
    # ポート10000（Render等のデフォルト）で起動
    async with websockets.serve(handler, "0.0.0.0", 10000):
        print("WebSocketサーバーが起動しました(Port:10000)")
        await asyncio.Future()  # 永続実行

if __name__ == "__main__":
    asyncio.run(main())