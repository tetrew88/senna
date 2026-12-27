"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostStateEvents.sennaHostStateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaHostStateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaHostStateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaHostStateEvent
    target = SennaHostTarget()
