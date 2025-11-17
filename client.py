import asyncio
import websockets
import json
from datetime import datetime
import random

async def send_factor_data(websocket):
    """每10秒向服务端发送因子数据"""
    try:
        while True:
            # 生成因子数据示例
            factor_data = {
                "timestamp": datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                "type": "factor_data",
                "data": {
                    "factor_1": round(random.uniform(0.1, 0.9), 4),
                    "factor_2": round(random.uniform(10, 100), 2),
                    "factor_3": round(random.uniform(-1, 1), 4),
                    "factor_4": round(random.uniform(0, 1000), 2),
                    "factor_5": round(random.uniform(0.5, 2.5), 4)
                }
            }
            
            # 发送因子数据
            await websocket.send(json.dumps(factor_data))
            print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 已发送因子数据")
            
            # 等待10秒
            await asyncio.sleep(10)
    except asyncio.CancelledError:
        # 任务被取消时正常退出
        pass
    except Exception as e:
        print(f"发送因子数据时发生错误: {e}")
        raise

async def receive_position_data(websocket):
    """接收服务端发送的调仓数据"""
    try:
        async for message in websocket:
            try:
                # 解析接收到的调仓数据
                data = json.loads(message)
                print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 接收到调仓数据: {data}")
                # 处理调仓数据，比如执行交易操作
            except json.JSONDecodeError:
                print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 接收到无效的JSON数据: {message}")
    except websockets.ConnectionClosed:
        print("与服务器的连接已关闭")
    except Exception as e:
        print(f"接收调仓数据时发生错误: {e}")
        raise

async def main():
    server_uri = "ws://localhost:8765"  # 替换为实际的服务器地址
    
    while True:
        try:
            print(f"尝试连接到服务器: {server_uri}")
            async with websockets.connect(server_uri) as websocket:
                print("已成功连接到服务器")
                
                # 创建发送因子数据的任务
                send_task = asyncio.create_task(send_factor_data(websocket))
                
                try:
                    # 接收调仓数据
                    await receive_position_data(websocket)
                finally:
                    # 取消发送任务
                    send_task.cancel()
                    await send_task
        except (websockets.ConnectionClosed, ConnectionRefusedError):
            print("无法连接到服务器，5秒后重试...")
            await asyncio.sleep(5)
        except Exception as e:
            print(f"发生未预期的错误: {e}")
            print("5秒后重试...")
            await asyncio.sleep(5)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("客户端已停止")