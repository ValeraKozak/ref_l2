import pytest
from src.tennis_game_refactored import TennisGame


def play_points(game, p1_points, p2_points):
    for _ in range(p1_points):
        game.won_point("Player 1")
    for _ in range(p2_points):
        game.won_point("Player 2")


def test_love_all():
    game = TennisGame("Player 1", "Player 2")
    assert game.get_score() == "Love-All"


def test_fifteen_all():
    game = TennisGame("Player 1", "Player 2")
    play_points(game, 1, 1)
    assert game.get_score() == "Fifteen-All"


def test_thirty_all():
    game = TennisGame("Player 1", "Player 2")
    play_points(game, 2, 2)
    assert game.get_score() == "Thirty-All"


def test_deuce_at_3_3():
    game = TennisGame("Player 1", "Player 2")
    play_points(game, 3, 3)
    assert game.get_score() == "Deuce"


def test_deuce_at_4_4():
    game = TennisGame("Player 1", "Player 2")
    play_points(game, 4, 4)
    assert game.get_score() == "Deuce"


def test_player1_advantage():
    game = TennisGame("Player 1", "Player 2")
    play_points(game, 4, 3)
    assert game.get_score() == "Advantage Player 1"


def test_player2_advantage():
    game = TennisGame("Player 1", "Player 2")
    play_points(game, 3, 4)
    assert game.get_score() == "Advantage Player 2"


def test_player1_win():
    game = TennisGame("Player 1", "Player 2")
    play_points(game, 5, 3)
    assert game.get_score() == "Win for Player 1"


def test_player2_win():
    game = TennisGame("Player 1", "Player 2")
    play_points(game, 2, 4)
    assert game.get_score() == "Win for Player 2"


def test_standard_score_fifteen_love():
    game = TennisGame("Player 1", "Player 2")
    play_points(game, 1, 0)
    assert game.get_score() == "Fifteen-Love"


def test_standard_score_thirty_forty():
    game = TennisGame("Player 1", "Player 2")
    play_points(game, 2, 3)
    assert game.get_score() == "Thirty-Forty"


def test_standard_score_forty_thirty():
    game = TennisGame("Player 1", "Player 2")
    play_points(game, 3, 2)
    assert game.get_score() == "Forty-Thirty"