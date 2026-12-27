"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostAccessEvents.sennaHostAccessEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaHostAccessEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaHostAccessEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaHostAccessEvent
    target = SennaHostTarget()
