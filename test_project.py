from project import get_player_choice, check_answer, display_result

# Test check_answer()
def test_check_answer():
    assert check_answer("Merilin", "Merilin") == True
    assert check_answer("merilin", "Merilin") == True
    assert check_answer("Brielle", "Merilin") == False
    assert check_answer("Mehak", "Merilin") == False
    print("All tests passed!")
