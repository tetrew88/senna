"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processComparisonEvents.processEqualityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_processEqualityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessEqualityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessEqualityChecked
    target = ProcessTarget()
