"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostComparisonEvents.sennaHostEqualityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaHostEqualityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaHostEqualityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaHostEqualityChecked
    target = SennaHostTarget()
