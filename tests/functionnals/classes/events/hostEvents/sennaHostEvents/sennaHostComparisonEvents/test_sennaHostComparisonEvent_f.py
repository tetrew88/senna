"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostComparisonEvents.sennaHostComparisonEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaHostComparisonEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaHostComparisonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaHostComparisonEvent
    target = SennaHostTarget()
