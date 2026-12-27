"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostComparisonEvents.sennaHostDiffChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaHostDiffChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaHostDiffChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaHostDiffChecked
    target = SennaHostTarget()
