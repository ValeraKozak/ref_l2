class TennisGame:
    LOVE = 0
    FIFTEEN = 1
    THIRTY = 2
    FORTY = 3
    MIN_ENDGAME_POINTS = 4
    WIN_DIFFERENCE = 2
    ADVANTAGE_DIFFERENCE = 1

    SCORE_NAMES = {
        LOVE: "Love",
        FIFTEEN: "Fifteen",
        THIRTY: "Thirty",
        FORTY: "Forty",
    }

    DEUCE = "Deuce"
    ADVANTAGE = "Advantage"
    WIN = "Win for"
    ALL_SUFFIX = "-All"

    def __init__(self, player1_name, player2_name):
        self.player1_name = player1_name
        self.player2_name = player2_name
        self.player1_score = 0
        self.player2_score = 0

    def won_point(self, player_name):
        if player_name == self.player1_name:
            self.player1_score += 1
        else:
            self.player2_score += 1

    def get_score(self):
        if self._is_equal_score():
            return self._get_equal_score()

        if self._is_endgame():
            return self._get_endgame_score()

        return self._get_regular_score()

    def _is_equal_score(self):
        return self.player1_score == self.player2_score

    def _is_endgame(self):
        return (
            self.player1_score >= self.MIN_ENDGAME_POINTS
            or self.player2_score >= self.MIN_ENDGAME_POINTS
        )

    def _get_equal_score(self):
        if self.player1_score >= self.FORTY:
            return self.DEUCE
        return self._point_to_text(self.player1_score) + self.ALL_SUFFIX

    def _get_endgame_score(self):
        difference = self.player1_score - self.player2_score

        if difference == self.ADVANTAGE_DIFFERENCE:
            return f"{self.ADVANTAGE} {self.player1_name}"
        if difference == -self.ADVANTAGE_DIFFERENCE:
            return f"{self.ADVANTAGE} {self.player2_name}"
        if difference >= self.WIN_DIFFERENCE:
            return f"{self.WIN} {self.player1_name}"
        return f"{self.WIN} {self.player2_name}"

    def _get_regular_score(self):
        player1_text = self._point_to_text(self.player1_score)
        player2_text = self._point_to_text(self.player2_score)
        return f"{player1_text}-{player2_text}"

    def _point_to_text(self, points):
        return self.SCORE_NAMES[points]