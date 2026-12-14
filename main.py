from factories.payment_method_factory import PaymentMethodFactory
from models.payment_status import PaymentStatus
from services.payment_gateway import PaymentGateway


def section(title):
    print(f"\n=== {title} ===")


gateway = PaymentGateway()
factory = PaymentMethodFactory

section("1. Singleton")
assert PaymentGateway() is gateway
print("PaymentGateway is a singleton")

section("2. Successful payments")
upi = factory.create_method("UPI", upi_id="pooja@upi")
t1 = gateway.make_payment(upi, 500)
print(t1)
assert t1.status == PaymentStatus.SUCCESS

net = factory.create_method("net_banking", bank_name="HDFC")
t2 = gateway.make_payment(net, 1200)
print(t2)
assert t2.status == PaymentStatus.SUCCESS

section("3. Validation failures")
bad_card = factory.create_method("CARD", card_number="1234", cvv="12")
t3 = gateway.make_payment(bad_card, 300)
print(t3)
assert t3.status == PaymentStatus.FAILED

bad_upi = factory.create_method("UPI", upi_id="no-at-sign")
t4 = gateway.make_payment(bad_upi, 100)
assert t4.status == PaymentStatus.FAILED
print(t4)

section("4. Wallet balance")
wallet = factory.create_method("WALLET", balance=50)
t5 = gateway.make_payment(wallet, 30)
assert t5.status == PaymentStatus.SUCCESS and wallet.balance == 20
print(t5, "| balance left:", wallet.balance)

t6 = gateway.make_payment(wallet, 30)
assert t6.status == PaymentStatus.FAILED and wallet.balance == 20
print(t6, "| balance left:", wallet.balance)

section("5. Refunds")
refunded = gateway.refund(t1.transaction_id)
print(refunded)
assert refunded.status == PaymentStatus.REFUNDED

for bad_id in (t1.transaction_id, t3.transaction_id):
    try:
        gateway.refund(bad_id)
    except ValueError as e:
        print("Expected error:", e)

section("6. Error cases")
try:
    factory.create_method("BITCOIN")
except ValueError as e:
    print("Expected error:", e)

try:
    gateway.make_payment(upi, -10)
except ValueError as e:
    print("Expected error:", e)

try:
    gateway.get_transaction("TXN9999")
except ValueError as e:
    print("Expected error:", e)

section("7. History")
print("Total transactions:", len(gateway.repo.get_all()))
assert len(gateway.repo.get_all()) == 6

print("\nALL TESTS PASSED")