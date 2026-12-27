"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileComparisonEvents.jsonFileEqualityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonFileEqualityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonFileEqualityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonFileEqualityChecked
    target = JsonFileTarget()
