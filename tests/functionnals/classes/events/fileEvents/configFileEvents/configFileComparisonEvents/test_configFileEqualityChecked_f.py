"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileComparisonEvents.configFileEqualityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_configFileEqualityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ConfigFileEqualityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ConfigFileEqualityChecked
    target = ConfigFileTarget()
