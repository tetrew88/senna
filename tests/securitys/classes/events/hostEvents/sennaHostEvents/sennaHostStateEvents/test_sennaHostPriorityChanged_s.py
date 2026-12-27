"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostStateEvents.sennaHostPriorityChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaHostPriorityChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaHostPriorityChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaHostPriorityChanged
    target = SennaHostTarget()
