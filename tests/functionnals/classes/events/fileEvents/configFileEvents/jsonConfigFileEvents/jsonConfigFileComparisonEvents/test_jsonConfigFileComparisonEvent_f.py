"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileComparisonEvents.jsonConfigFileComparisonEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonConfigFileComparisonEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonConfigFileComparisonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonConfigFileComparisonEvent
    target = JsonConfigFileTarget()
