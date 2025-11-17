# 双向实时通信系统

## 项目简介

这是一个基于Python和WebSocket的双向实时通信系统，用于在不同局域网中的服务端和客户端之间进行定时数据交换。

## 功能特点

- 客户端每10秒向服务端发送因子数据
- 服务端每30分钟向客户端发送调仓数据
- 支持自动重连和错误处理
- 跨局域网通信支持

## 快速开始

### 安装依赖

```bash
pip install websockets
```

### 运行服务端

```bash
python server.py
```

### 配置并运行客户端

1. 编辑 `client.py`，修改服务端地址：
   ```python
   server_uri = "ws://服务器IP:8765"  # 替换为实际的服务器地址
   ```

2. 运行客户端：
   ```bash
   python client.py
   ```

## 示例数据格式

### 因子数据 (客户端→服务端)

```json
{
  "timestamp": "2025-11-17 12:34:56",
  "type": "factor_data",
  "data": {
    "factor_1": 0.1234,
    "factor_2": 56.78,
    "factor_3": -0.1234,
    "factor_4": 123.45,
    "factor_5": 1.2345
  }
}
```

### 调仓数据 (服务端→客户端)

```json
{
  "timestamp": "2025-11-17 12:34:56",
  "type": "position_adjustment",
  "data": {
    "stock_1": {"code": "600000", "weight": 0.25, "action": "buy"},
    "stock_2": {"code": "600036", "weight": 0.20, "action": "hold"},
    "stock_3": {"code": "601318", "weight": 0.15, "action": "sell"},
    "stock_4": {"code": "000858", "weight": 0.10, "action": "buy"},
    "stock_5": {"code": "000333", "weight": 0.30, "action": "hold"}
  }
}
```

## 跨局域网配置

1. 确保服务端防火墙允许8765端口入站连接
2. 配置端口映射或使用内网穿透工具
3. 客户端使用服务端的公网IP地址

## 退出程序

按 `Ctrl+C` 停止服务端或客户端

