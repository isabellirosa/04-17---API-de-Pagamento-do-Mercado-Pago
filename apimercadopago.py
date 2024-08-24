import mercadopago

def gerar_link_pagamento():
    sdk = mercadopago.SDK(
        "APP_USR-8079640270535236-082419-cdffa99af5d8ba5a7f3675a1c0cb8e75-1955402575"
    )
    payment_data = {
        "items": [
            {
                "id": "1",
                "title": "Meu amor por voce",
                "quantity": 1,
                "currency_id": "BRL",
                "unit_price": 1.0,
            }
        ],
        "back_urls": {
            "success": "http://127.0.0.1:5000/compracerta",
            "failure": "http://127.0.0.1:5000/compraerrada",
            "pending": "http://127.0.0.1:5000/compraerrada",
        },
        "auto_return": "all",
    }
    result = sdk.preference().create(payment_data)
    payment = result["response"]
    link_iniciar_pagamento = payment['init_point']
    print(payment)
    return link_iniciar_pagamento
    