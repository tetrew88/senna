"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileStateEvents.jsonFileUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonFileUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonFileUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonFileUnlocked
    target = JsonFileTarget()
