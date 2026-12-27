"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostStateEvents.sennaHostStateChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaHostStateChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaHostStateChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaHostStateChanged
    target = SennaHostTarget()
