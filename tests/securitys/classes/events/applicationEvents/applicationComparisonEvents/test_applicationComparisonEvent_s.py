"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationComparisonEvents.applicationComparisonEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationComparisonEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationComparisonEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationComparisonEvent
    target = ApplicationTarget()
