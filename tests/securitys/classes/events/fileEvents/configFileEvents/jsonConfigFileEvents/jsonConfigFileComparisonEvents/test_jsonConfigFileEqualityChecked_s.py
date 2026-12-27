"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileComparisonEvents.jsonConfigFileEqualityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonConfigFileEqualityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonConfigFileEqualityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonConfigFileEqualityChecked
    target = JsonConfigFileTarget()
