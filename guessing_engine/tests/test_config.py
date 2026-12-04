# test_config.py: tests the configuration values for the game

# This test module is designed to test the loadConfig and hasRightType functions from the config module. It checks that a missing, broken, empty or wrongly shaped config file falls back to the default settings and reports a problem. It also checks that good values override the defaults, that values with the wrong type keep their default, that unknown settings are ignored and that the real config.json file in the project is valid.

# TODO: add Doxygen-style comments to this module "test_config.py".
# TODO: reduce repeated code in the test cases by using pytest.mark.parametrize and fixtures, for example one parametrized test for every broken-file case.
# TODO: add a test for a config file that exists but cannot be read, which covers the OSError path in loadConfig.
# TODO: add tests for leaderboard_sort values that are not allowed and for warnings about unknown settings once those checks are added.
# TODO: add tests for saveConfig, resetting to defaults, command-line overrides and config version migration once they are added.
# TODO: test every setting in the defaults dictionary with both a good value and a bad value so new settings cannot be added without being covered.

# Import the json module to turn Python dictionaries into JSON text [1], the Path class from the pathlib module to build file paths [2] and the loadConfig and hasRightType functions and the defaults dictionary from the config module [3].

import json # [1]
from pathlib import Path # [2]
from engine.config import loadConfig, hasRightType, defaults # [3]

# This function writes the given text to a config.json file in the given folder and returns the path to the file as a string. It builds the path to the file [1], writes the text using UTF-8 encoding [2] and returns the path as a string so it can be passed to loadConfig [3].

def writeConfig(folder, text):

    """Write the given text to a config.json file in the specified folder and return the path to the file as a string."""

    # [1] Create a Path object for a config.json file inside the given folder.

    path = folder / "config.json"

    # [2] Write the given text to the config.json file using UTF-8 encoding.

    path.write_text(text, encoding = "utf-8")

    # [3] Return the path to the config.json file as a string.

    return str(path)


# The TestConfig class holds the tests for the loadConfig and hasRightType functions. Many of the tests use the tmp_path argument which is a fresh empty folder that pytest makes for each test and removes afterwards so the tests never touch the real config file.

class TestConfig:

    """A class that holds tests for the loadConfig and hasRightType functions. The tmp_path argument is a fresh empty folder that pytest makes for each test and removes afterwards."""

    # This test checks that a missing config file gives the default settings and one problem. It loads a config file that does not exist [1] and checks the defaults are used and the problem says the file is missing [2].

    def testMissingFileGivesDefaults(self, tmp_path):

        """Test that a missing config file gives the defaults and one problem."""

        # [1] Load the configuration from a file that does not exist in the temporary folder and store the returned settings and problems.

        settings, problems = loadConfig(str(tmp_path / "nothing.json"))

        # [2] Check that the settings are the same as the defaults and that the problems list holds one message saying the file was missing and the defaults were used.

        assert settings == defaults, "The defaults should be used."
        assert problems == ["config file missing so defaults used"], "The problem should say the file is missing."

    # This test checks that a config file with broken JSON gives the default settings and one problem. It writes broken JSON to a config file [1], loads it [2] and checks the defaults are used and the problem says the file is broken [3].

    def testBrokenJsonGivesDefaults(self, tmp_path):

        """Test that a broken JSON config file gives the defaults and one problem."""

        # [1] Write text that is not valid JSON to a config.json file in the temporary folder and store the path to the file.

        path = writeConfig(tmp_path, "{ this is not json")

        # [2] Load the configuration from the broken file and store the returned settings and problems.

        settings, problems = loadConfig(path)

        # [3] Check that the settings are the same as the defaults and that the problems list holds one message saying the file was broken and the defaults were used.

        assert settings == defaults, "The defaults should be used."
        assert problems == ["config file broken so defaults used"], "The problem should say the file is broken."

    # This test checks that an empty config file gives the default settings and at least one problem. It writes an empty config file [1], loads it [2] and checks the defaults are used and a problem was reported [3].

    def testEmptyFileGivesDefaults(self, tmp_path):

        """Test that an empty config file gives the defaults and at least one problem."""

        # [1] Write an empty string to a config.json file in the temporary folder and store the path to the file.

        path = writeConfig(tmp_path, "")

        # [2] Load the configuration from the empty file and store the returned settings and problems.

        settings, problems = loadConfig(path)

        # [3] Check that the settings are the same as the defaults and that at least one problem was reported.

        assert settings == defaults, "The defaults should be used."
        assert len(problems) >= 1, "There should be a problem."

    # This test checks that a config file holding valid JSON that is not a dictionary gives the default settings and one problem. It writes a JSON list to a config file [1], loads it [2] and checks the defaults are used and the problem says the file is broken [3].

    def testNotADictionaryGivesDefaults(self, tmp_path):

        """Test that a config file containing valid JSON that is not a dictionary gives the defaults and one problem."""

        # [1] Write a valid JSON list to a config.json file in the temporary folder and store the path to the file. A list is valid JSON but it is the wrong shape for a config file.

        path = writeConfig(tmp_path, "[1, 2, 3]")

        # [2] Load the configuration from the file and store the returned settings and problems.

        settings, problems = loadConfig(path)

        # [3] Check that the settings are the same as the defaults and that the problems list holds one message saying the file was broken and the defaults were used.

        assert settings == defaults, "The defaults should be used."
        assert problems == ["config file broken so defaults used"], "The problem should say the file is broken."

    # This test checks that a config file with good values overrides the default settings with no problems. It writes three good settings to a config file [1] and loads it [2]. It then checks the three settings were changed [3], that a setting not in the file kept its default [4] and that no problems were reported [5].

    def testGoodValuesOverrideTheDefaults(self, tmp_path):

        """Test that a config file containing valid settings overrides the default settings with no problems."""

        # [1] Turn a dictionary of three good settings into JSON text using json.dumps and write it to a config.json file in the temporary folder. Store the path to the file.

        path = writeConfig(tmp_path, json.dumps({"use_rich": True, "leaderboard_sort": "merge", "attempt_limit": 10}))

        # [2] Load the configuration from the file and store the returned settings and problems.

        settings, problems = loadConfig(path)

        # [3] Check that use_rich, leaderboard_sort and attempt_limit were all changed to the values in the file.

        assert settings["use_rich"] == True, "use_rich should be changed."
        assert settings["leaderboard_sort"] == "merge", "leaderboard_sort should be changed."
        assert settings["attempt_limit"] == 10, "attempt_limit should be changed."

        # [4] Check that bot_mode is still False because it was not in the file so it should keep its default value.

        assert settings["bot_mode"] == False, "Settings that were not in the file keep their default."

        # [5] Check that the problems list is empty because every value in the file was good.

        assert problems == [], "There should be no problems."

    # This test checks that a setting with the wrong type keeps its default value and reports a problem while the other good settings still load. It writes one bad setting and one good setting to a config file [1] and loads it [2]. It then checks the bad setting kept its default [3], the good setting loaded [4] and the problem names the bad setting [5].

    def testWrongTypeKeepsTheDefault(self, tmp_path):

        """Test that a config file containing a setting with the wrong type keeps its default value and reports a problem while other valid settings still load correctly."""

        # [1] Write a config file where use_rich is the text "yes" instead of a boolean and bot_mode is a proper boolean. Store the path to the file.

        path = writeConfig(tmp_path, json.dumps({"use_rich": "yes", "bot_mode": True}))

        # [2] Load the configuration from the file and store the returned settings and problems.

        settings, problems = loadConfig(path)

        # [3] Check that use_rich is still False because "yes" is the wrong type so the default should be kept.

        assert settings["use_rich"] == False, "The bad value should keep its default."

        # [4] Check that bot_mode is True because it had the right type so it should still load.

        assert settings["bot_mode"] == True, "The good value should still load."

        # [5] Check that the problems list holds one message naming use_rich as the setting with the wrong type.

        assert problems == ["wrong type for use_rich"], "The problem should name the setting."

    # This test checks that a setting the game does not know about is ignored and does not count as a problem. It writes an unknown setting to a config file [1] and loads it [2]. It then checks the unknown setting was not added [3] and no problems were reported [4].

    def testUnknownSettingsAreIgnored(self, tmp_path):

        """Test that a config file containing an unknown setting ignores that setting and does not report any problems."""

        # [1] Write a config file holding a setting called secret_range that the game does not know about. Store the path to the file.

        path = writeConfig(tmp_path, json.dumps({"secret_range": 500}))

        # [2] Load the configuration from the file and store the returned settings and problems.

        settings, problems = loadConfig(path)

        # [3] Check that secret_range was not added to the settings because unknown settings should be ignored.

        assert "secret_range" not in settings, "Unknown settings should not be added."

        # [4] Check that the problems list is empty because an unknown setting is not treated as a problem.

        assert problems == [], "Unknown settings are not a problem."

    # This test checks that the attempt_limit setting can only be None or a whole number of 1 or more. It checks the values that should be allowed [1] and the values that should be refused [2].

    def testAttemptLimitRules(self):

        """Test that the "attempt_limit" setting can be None or a whole number of 1 or more and nothing else."""

        # [1] Check that None is allowed because it means unlimited attempts and that 5 and 1 are allowed because they are whole numbers of 1 or more. 1 is the smallest limit allowed.

        assert hasRightType("attempt_limit", None) == True, "None means unlimited so it is allowed."
        assert hasRightType("attempt_limit", 5) == True, "A positive whole number is allowed."
        assert hasRightType("attempt_limit", 1) == True, "1 is the smallest allowed limit."

        # [2] Check that 0, negative numbers and decimals are refused. Also check that True is refused because Python treats True as the number 1 and it must not be accepted as a limit.

        assert hasRightType("attempt_limit", 0) == False, "0 is not allowed."
        assert hasRightType("attempt_limit", -2) == False, "Negative numbers are not allowed."
        assert hasRightType("attempt_limit", 2.5) == False, "Decimals are not allowed."
        assert hasRightType("attempt_limit", True) == False, "True must not count as the number 1."

    # This test checks the type rules for the other settings. It checks that boolean settings only accept real booleans [1], that path settings only accept text [2] and that setting names the game does not know about are refused [3].

    def testOtherTypeRules(self):

        """Test that booleans must be real booleans paths must be text and unknown setting names are rejected."""

        # [1] Check that use_rich accepts True but refuses the number 1 because a number is not a boolean.

        assert hasRightType("use_rich", True) == True, "A boolean is allowed."
        assert hasRightType("use_rich", 1) == False, "A number is not a boolean."

        # [2] Check that history_storage accepts a file path as text but refuses the number 5 because a number is not a path.

        assert hasRightType("history_storage", "data/history.json") == True, "Text is allowed for a path."
        assert hasRightType("history_storage", 5) == False, "A number is not a path."

        # [3] Check that an unknown setting name is refused even when it is given a valid boolean value so only known settings are accepted.

        assert hasRightType("not_a_setting", True) == False, "Unknown setting names are rejected."

    # This test checks that the real config.json file in the project loads with no problems and has the attempt limit turned off by default. It builds the path to the real config file [1], loads it [2] and checks there are no problems and the attempt limit is None [3].

    def testTheRealConfigFileIsValid(self):

        """Test that the real config.json file in the project loads with no problems and has the expected default values."""

        # [1] Build the path to the real config.json file. __file__ is the path to this test file so going up two parents reaches the project folder where config.json is kept.

        path = Path(__file__).parent.parent / "config.json"

        # [2] Load the configuration from the real config.json file and store the returned settings and problems.

        settings, problems = loadConfig(str(path))

        # [3] Check that the problems list is empty and that attempt_limit is None meaning the attempt limit is turned off by default.

        assert problems == [], "The real config file should have no problems."
        assert settings["attempt_limit"] is None, "The attempt limit should be off by default."
