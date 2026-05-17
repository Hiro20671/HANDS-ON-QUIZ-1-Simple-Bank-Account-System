from django.db import models

class Account(models.Model):
    name = models.CharField(max_length=255)
    _balance = models.FloatField(default=0.0)

    def display_info(self):
        balance_str = int(self._balance) if self._balance.is_integer() else self._balance
        return f"Account of {self.name} has balance {balance_str}"

    def deposit(self, amount):
        if amount > 0:
            self._balance += amount
            self.save()

    def withdraw(self, amount):
        if amount <= self._balance:
            self._balance -= amount
            self.save()

    def get_balance(self):
        return self._balance

    def set_balance(self, amount):
        if amount >= 0:
            self._balance = amount
            self.save()
