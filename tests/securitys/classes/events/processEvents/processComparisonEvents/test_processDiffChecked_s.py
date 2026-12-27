"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processComparisonEvents.processDiffChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_processDiffChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessDiffChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessDiffChecked
    target = ProcessTarget()
