from datetime import date
from decimal import Decimal

from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from django.test import TestCase
from django.urls import reverse

from .models import Games, Review, ProfileModel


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


class LibraryTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="owner", password="test")
        self.other = User.objects.create_user(username="other", password="test")
        self.game = Games.objects.create(name="Game", genre="Action",
                                         release_date=date(2023, 1, 1))
        self.profile = ProfileModel.objects.get(user=self.user)
        self.other_profile = ProfileModel.objects.get(user=self.other)
        self.profile.games_lib.add(self.game)
        self.other_profile.games_lib.add(self.game)
        self.client.force_login(self.user)

    def test_remove_game_only_from_current_library(self):
        response = self.client.post(reverse("delete_game", args=[self.game.id]))
        self.assertRedirects(response, reverse("profile"))
        self.assertFalse(self.profile.games_lib.filter(pk=self.game.pk).exists())
        self.assertTrue(self.other_profile.games_lib.filter(pk=self.game.pk).exists())

    def test_get_cannot_remove_game(self):
        response = self.client.get(reverse("delete_game", args=[self.game.id]))
        self.assertEqual(response.status_code, 405)
        self.assertTrue(self.profile.games_lib.filter(pk=self.game.pk).exists())

    def test_buy_game_requires_post(self):
        self.profile.games_lib.clear()
        url = reverse("buy_game", args=[self.game.id])
        self.assertEqual(self.client.get(url).status_code, 405)
        self.assertFalse(self.profile.games_lib.exists())
        self.assertEqual(self.client.post(url).status_code, 302)
        self.assertTrue(self.profile.games_lib.filter(pk=self.game.pk).exists())
