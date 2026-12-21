import unittest

import AI_TicTac as game


class TicTacToeTests(unittest.TestCase):
    def test_initial_state_and_first_player(self):
        board = game.initial_state()
        self.assertEqual(game.player(board), game.X)
        self.assertEqual(len(game.actions(board)), 9)
        self.assertFalse(game.terminal(board))

    def test_result_does_not_mutate_input(self):
        board = game.initial_state()
        next_board = game.result(board, (1, 1))
        self.assertIsNone(board[1][1])
        self.assertEqual(next_board[1][1], game.X)
        self.assertEqual(game.player(next_board), game.O)

    def test_invalid_action_is_rejected(self):
        board = game.result(game.initial_state(), (0, 0))
        with self.assertRaises(Exception):
            game.result(board, (0, 0))

    def test_winner_and_utility(self):
        board = [[game.X, game.X, game.X], [game.O, None, game.O], [None, None, None]]
        self.assertEqual(game.winner(board), game.X)
        self.assertTrue(game.terminal(board))
        self.assertEqual(game.utility(board), 1)

    def test_minimax_blocks_immediate_loss(self):
        board = [[game.O, game.O, None], [game.X, None, None], [None, game.X, None]]
        self.assertEqual(game.minimax(board), (0, 2))


if __name__ == "__main__":
    unittest.main()
