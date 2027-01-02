"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personComparisonEvents.personComparisonEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_personComparisonEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonComparisonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonComparisonEvent
    target = PersonTarget()
