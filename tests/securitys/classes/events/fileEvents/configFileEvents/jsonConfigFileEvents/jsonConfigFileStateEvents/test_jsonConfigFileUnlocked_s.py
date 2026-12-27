"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileStateEvents.jsonConfigFileUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonConfigFileUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonConfigFileUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonConfigFileUnlocked
    target = JsonConfigFileTarget()
