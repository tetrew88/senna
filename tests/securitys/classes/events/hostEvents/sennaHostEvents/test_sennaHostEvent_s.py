"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaHostEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaHostEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaHostEvent
    target = SennaHostTarget()
