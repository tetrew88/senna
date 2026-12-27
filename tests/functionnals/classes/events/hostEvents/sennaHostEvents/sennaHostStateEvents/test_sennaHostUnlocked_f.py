"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostStateEvents.sennaHostUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaHostUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaHostUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaHostUnlocked
    target = SennaHostTarget()
