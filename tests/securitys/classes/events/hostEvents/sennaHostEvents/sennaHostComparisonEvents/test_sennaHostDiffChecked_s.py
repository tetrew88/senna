"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostComparisonEvents.sennaHostDiffChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaHostDiffChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaHostDiffChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaHostDiffChecked
    target = SennaHostTarget()
