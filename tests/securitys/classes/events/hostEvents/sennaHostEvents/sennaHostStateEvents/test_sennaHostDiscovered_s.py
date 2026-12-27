"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostStateEvents.sennaHostDiscovered import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaHostDiscovered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaHostDiscovered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaHostDiscovered
    target = SennaHostTarget()
