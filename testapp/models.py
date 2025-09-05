from django.db import models
from django.contrib.auth.models import User

class Calculation(models.Model):
    input_1 = models.DecimalField(max_digits=20, decimal_places=10)
    input_2 = models.DecimalField(max_digits=20, decimal_places=10)
    operation = models.CharField(max_length=10, choices=[
        ('add', 'Addition'),
        ('subtract', 'Subtraction'),
        ('multiply', 'Multiplication'),
        ('divide', 'Division'),
    ])
    result = models.DecimalField(max_digits=20, decimal_places=10, blank=True, null=True)
    timestamp = models.DateTimeField(auto_now_add=True)

    def clean(self):
        from django.core.exceptions import ValidationError
        if self.operation == 'divide' and self.input_2 == 0:
            raise ValidationError("Cannot divide by zero.")

    def save(self, *args, **kwargs):
        self.clean()
        if self.operation == 'add':
            self.result = self.input_1 + self.input_2
        elif self.operation == 'subtract':
            self.result = self.input_1 - self.input_2
        elif self.operation == 'multiply':
            self.result = self.input_1 * self.input_2
        elif self.operation == 'divide':
            self.result = self.input_1 / self.input_2
        super(Calculation, self).save(*args, **kwargs)

    def __str__(self):
        return f"{self.input_1} {self.operation} {self.input_2} = {self.result}"