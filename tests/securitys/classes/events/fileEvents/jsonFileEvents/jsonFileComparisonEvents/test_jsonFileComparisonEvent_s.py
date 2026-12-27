"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileComparisonEvents.jsonFileComparisonEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonFileComparisonEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonFileComparisonEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonFileComparisonEvent
    target = JsonFileTarget()
