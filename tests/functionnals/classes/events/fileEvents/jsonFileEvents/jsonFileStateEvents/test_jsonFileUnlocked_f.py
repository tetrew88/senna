"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileStateEvents.jsonFileUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonFileUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonFileUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonFileUnlocked
    target = JsonFileTarget()
