"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostSerializationEvents.sennaHostSerializationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaHostSerializationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaHostSerializationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaHostSerializationEvent
    target = SennaHostTarget()
