"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationComparisonEvents.applicationComparisonEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationComparisonEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationComparisonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationComparisonEvent
    target = ApplicationTarget()
