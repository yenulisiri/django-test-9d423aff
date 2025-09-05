from django.test import TestCase
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Calculation

class ModelTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )

    def test_model_creation(self):
        calculation = Calculation.objects.create(
            input_1=5.0,
            input_2=3.0,
            operation='add'
        )
        self.assertEqual(calculation.input_1, 5.0)
        self.assertEqual(calculation.input_2, 3.0)
        self.assertEqual(calculation.operation, 'add')
        self.assertEqual(calculation.result, 8.0)

    def test_model_validation(self):
        with self.assertRaises(ValidationError) as context:
            Calculation.objects.create(
                input_1=5.0,
                input_2=0.0,
                operation='divide'
            )
        self.assertEqual(str(context.exception), "['Cannot divide by zero.']") # Changed this line

        calculation = Calculation.objects.create(
                input_1=10.0,
                input_2=2.0,
                operation='divide'
            )
        self.assertEqual(calculation.result, 5.0)


    def test_model_methods(self):
        calculation_add = Calculation.objects.create(
            input_1=5.0,
            input_2=3.0,
            operation='add'
        )
        self.assertEqual(calculation_add.result, 8.0)

        calculation_subtract = Calculation.objects.create(
            input_1=5.0,
            input_2=3.0,
            operation='subtract'
        )
        self.assertEqual(calculation_subtract.result, 2.0)

        calculation_multiply = Calculation.objects.create(
            input_1=5.0,
            input_2=3.0,
            operation='multiply'
        )
        self.assertEqual(calculation_multiply.result, 15.0)

        calculation_divide = Calculation.objects.create(
            input_1=10.0,
            input_2=2.0,
            operation='divide'
        )
        self.assertEqual(calculation_divide.result, 5.0)

    def test_model_string_representation(self):
        calculation = Calculation.objects.create(
            input_1=5.0,
            input_2=3.0,
            operation='add'
        )
        self.assertEqual(str(calculation), "5.0000000000 add 3.0000000000 = 8.0000000000")