"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileComparisonEvents.jsonConfigFileComparisonEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonConfigFileComparisonEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonConfigFileComparisonEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonConfigFileComparisonEvent
    target = JsonConfigFileTarget()
