"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileComparisonEvents.configFileEqualityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_configFileEqualityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ConfigFileEqualityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ConfigFileEqualityChecked
    target = ConfigFileTarget()
