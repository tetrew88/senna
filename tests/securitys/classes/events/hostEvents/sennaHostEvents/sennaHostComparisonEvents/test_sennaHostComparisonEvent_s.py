"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostComparisonEvents.sennaHostComparisonEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaHostComparisonEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaHostComparisonEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaHostComparisonEvent
    target = SennaHostTarget()
