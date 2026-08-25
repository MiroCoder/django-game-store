from datetime import date
from decimal import Decimal

from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from django.test import TestCase

from .models import Games, Review


class ReviewModelTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username="tester",
            password="test",
        )

        self.game = Games.objects.create(
            name="Test Game",
            genre="Action",
            regular_price=Decimal("10.99"),
            release_date=date(2023, 1, 1),
            company="Test Company",
            image="test.jpg",
        )

    def test_review_string_representation(self):
        review = Review.objects.create(
            user=self.user,
            game=self.game,
            rating=5,
            text="Amazing game",
        )

        self.assertEqual(str(review), "tester - Test Game - 5/5")

    def test_review_rating_cannot_be_greater_than_5(self):
        review = Review(
            user=self.user,
            game=self.game,
            rating=6,
            text="Invalid rating",
        )

        with self.assertRaises(ValidationError):
            review.full_clean()
