"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileComparisonEvents.jsonFileComparisonEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonFileComparisonEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonFileComparisonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonFileComparisonEvent
    target = JsonFileTarget()
