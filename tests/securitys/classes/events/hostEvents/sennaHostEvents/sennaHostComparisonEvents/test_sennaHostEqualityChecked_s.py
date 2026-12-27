"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostComparisonEvents.sennaHostEqualityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaHostEqualityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaHostEqualityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaHostEqualityChecked
    target = SennaHostTarget()
