"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileComparisonEvents.configFileComparisonEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_configFileComparisonEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ConfigFileComparisonEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ConfigFileComparisonEvent
    target = ConfigFileTarget()
