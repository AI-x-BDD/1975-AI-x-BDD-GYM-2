# 訂單結帳 類別設計

## 類別圖

```mermaid
classDiagram
    class OrderService {
        +checkout(cartId) Order
    }
    class OrderRepository {
        +save(order) void
    }
    class PaymentGateway {
        +charge(order) PaymentResult
    }
    OrderService --> OrderRepository
    OrderService --> PaymentGateway
```

## 設計說明

| 類別 | 職責 |
|---|---|
| OrderService | 建立訂單並完成結帳 |
| OrderRepository | 儲存訂單 |
| PaymentGateway | 向金流商請款 |

## 實作順序

1. OrderRepository
2. PaymentGateway
3. OrderService
