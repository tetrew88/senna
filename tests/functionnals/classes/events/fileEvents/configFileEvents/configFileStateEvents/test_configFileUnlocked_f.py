"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileStateEvents.configFileUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_configFileUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ConfigFileUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ConfigFileUnlocked
    target = ConfigFileTarget()
