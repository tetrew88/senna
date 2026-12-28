"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationComparisonEvents.applicationDiffChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationDiffChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationDiffChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationDiffChecked
    target = ApplicationTarget()
