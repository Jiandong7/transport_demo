import asyncio
import websockets
import json
from datetime import datetime

# 存储连接的客户端
connected_clients = set()

async def handle_client(websocket):
    # 添加客户端到连接集合
    connected_clients.add(websocket)
    print(f"客户端已连接，当前连接数: {len(connected_clients)}")
    
    try:
        # 启动发送调仓数据的任务
        send_task = asyncio.create_task(send_position_data(websocket))
        
        # 处理接收因子数据
        async for message in websocket:
            try:
                # 解析接收到的因子数据
                data = json.loads(message)
                print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 接收到因子数据: {data}")
                # 这里可以处理因子数据，比如保存到数据库或进行计算
            except json.JSONDecodeError:
                print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 接收到无效的JSON数据: {message}")
    except websockets.ConnectionClosed:
        print(f"客户端已断开连接")
    finally:
        # 取消发送任务
        send_task.cancel()
        try:
            # 从连接集合中移除客户端（确保客户端在集合中）
            if websocket in connected_clients:
                connected_clients.remove(websocket)
        except KeyError:
            pass
        print(f"客户端已移除，当前连接数: {len(connected_clients)}")

async def send_position_data(websocket):
    """每30分钟向客户端发送调仓数据"""
    try:
        while True:
            # 生成调仓数据示例
            position_data = {
                "timestamp": datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                "type": "position_adjustment",
                "data": {
                    "stock_1": {"code": "600000", "weight": 0.25, "action": "buy"},
                    "stock_2": {"code": "600036", "weight": 0.20, "action": "hold"},
                    "stock_3": {"code": "601318", "weight": 0.15, "action": "sell"},
                    "stock_4": {"code": "000858", "weight": 0.10, "action": "buy"},
                    "stock_5": {"code": "000333", "weight": 0.30, "action": "hold"}
                }
            }
            
            # 发送调仓数据
            await websocket.send(json.dumps(position_data))
            print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 已发送调仓数据")
            
            # 等待30分钟
            await asyncio.sleep(1800)  # 30分钟 = 1800秒
    except asyncio.CancelledError:
        # 任务被取消时正常退出
        pass
    except Exception as e:
        print(f"发送调仓数据时发生错误: {e}")

async def main():
    # 启动WebSocket服务器
    async with websockets.serve(handle_client, "0.0.0.0", 8765):
        print(f"服务器已启动，监听端口 8765")
        print(f"等待客户端连接...")
        # 保持服务器运行
        await asyncio.Future()

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("服务器已停止")