"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processComparisonEvents.processEqualityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_processEqualityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessEqualityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessEqualityChecked
    target = ProcessTarget()
