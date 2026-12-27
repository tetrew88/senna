"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileComparisonEvents.jsonConfigFileEqualityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonConfigFileEqualityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonConfigFileEqualityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonConfigFileEqualityChecked
    target = JsonConfigFileTarget()
