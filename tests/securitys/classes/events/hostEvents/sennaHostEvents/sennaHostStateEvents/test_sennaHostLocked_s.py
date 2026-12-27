"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostStateEvents.sennaHostLocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaHostLocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaHostLocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaHostLocked
    target = SennaHostTarget()
