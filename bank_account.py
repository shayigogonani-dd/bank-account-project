"""پروژه پایانی کارگاه کامپیوتر: سیستم مدیریت حساب‌های بانکی"""


class BankAccount:
    def __init__(self, owner, balance, is_active=True):
        self.owner = owner
        # وضعیت حساب باید قبل از موجودی تعریف شود، چون setter موجودی آن را بررسی می‌کند
        self.is_active = True
        self._history = []
        self.balance = balance
        self.is_active = is_active

    # ---------- فاز ۱: مدیریت موجودی ----------
    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, value):
        self._check_active()
        if value < 0:
            raise ValueError("موجودی نمی‌تواند منفی باشد")
        self._balance = value

    def _check_active(self):
        if not self.is_active:
            raise ValueError("حساب مسدود است")

    def deposit(self, amount):
        self._check_active()
        if amount <= 0:
            raise ValueError("مبلغ واریز باید مثبت باشد")
        self.balance += amount
        # اگر خط بالا خطا دهد، تراکنش در تاریخچه ثبت نمی‌شود
        self._history.append(f"Deposit: {amount}")

    # در صورت پروژه، نام متد یک جا deposite نوشته شده است
    deposite = deposit

    def withdraw(self, amount):
        self._check_active()
        if amount <= 0:
            raise ValueError("مبلغ برداشت باید مثبت باشد")
        if amount > self.balance:
            raise ValueError("موجودی کافی نیست")
        self.balance -= amount
        self._history.append(f"Withdraw: {amount}")

    # ---------- فاز ۲: تاریخچه و رفتار لیست‌گونه ----------
    @property
    def history(self):
        return self._history.copy()  # کپی، تا لیست اصلی از بیرون دستکاری نشود

    def __len__(self):
        return len(self._history)

    def __getitem__(self, index):
        return self._history[index]

    # ---------- فاز ۳: بازنویسی عملگرها ----------
    def __str__(self):
        return f"حساب {self.owner} | موجودی: {self.balance} تومان"

    def __repr__(self):
        return f"BankAccount({self.owner!r}, {self.balance})"

    def __eq__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented
        return self.balance == other.balance

    def __lt__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented
        return self.balance < other.balance

    def __add__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented
        return BankAccount(f"{self.owner} & {other.owner}",
                           self.balance + other.balance)

    def __iadd__(self, amount):
        self.deposit(amount)  # همان اعتبارسنجی deposit
        return self  # اگر self برنگردد، متغیر برابر None می‌شود

    # ---------- فاز ۴: تبدیل نوع و وضعیت ----------
    def account_close(self):
        self.is_active = False

    def __float__(self):
        return float(self.balance)

    def __bool__(self):
        return self.is_active and self.balance > 0


def main():
    print("--- 1. ساخت حساب ---")
    account = BankAccount("Ali", 5000)
    print(account)
    print(repr(account))

    print("\n--- 2. تراکنش‌ها و تاریخچه ---")
    account.deposit(2000)
    account.withdraw(1000)
    account += 500
    print("تاریخچه:", account.history)
    print("تعداد تراکنش‌ها:", len(account))
    print("اولین تراکنش:", account[0])
    print("دومین تراکنش:", account[1])

    copy_list = account.history
    copy_list.append("Fake")
    print("تاریخچه پس از دستکاری کپی:", account.history)

    try:
        account.withdraw(100000)
    except ValueError as e:
        print("خطا:", e)

    try:
        account.deposit(-10)
    except ValueError as e:
        print("خطا:", e)

    print("\n--- 3. اعتبارسنجی موجودی ---")
    try:
        account.balance = -500
    except ValueError as e:
        print("خطا:", e)

    print("\n--- 4. حساب دوم ---")
    acc2 = BankAccount("Reza", 3000)
    print(acc2)

    print("\n--- 5. مقایسه ---")
    print(account == acc2)
    print(account > acc2)
    print(account < acc2)

    print("\n--- 6. جمع دو حساب ---")
    acc3 = account + acc2
    print(acc3)

    print("\n--- 7. غیرفعال کردن حساب ---")
    account.account_close()
    try:
        account.deposit(1000)
    except ValueError as e:
        print("خطا:", e)

    print("\n--- 8. تبدیل نوع و وضعیت منطقی ---")
    print(float(account))
    for acc in (account, acc2):
        if acc:
            print(f"حساب {acc.owner} فعال و دارای موجودی است")
        else:
            print(f"حساب {acc.owner} غیرفعال است یا موجودی ندارد")


if __name__ == "__main__":
    main()
