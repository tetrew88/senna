"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileStateEvents.configFileUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_configFileUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ConfigFileUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ConfigFileUnlocked
    target = ConfigFileTarget()
