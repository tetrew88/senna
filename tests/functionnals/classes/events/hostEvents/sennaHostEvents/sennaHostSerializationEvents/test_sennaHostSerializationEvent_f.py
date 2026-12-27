"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostSerializationEvents.sennaHostSerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaHostSerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaHostSerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaHostSerializationEvent
    target = SennaHostTarget()
