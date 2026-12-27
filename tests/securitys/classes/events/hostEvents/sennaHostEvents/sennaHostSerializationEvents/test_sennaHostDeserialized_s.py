"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostSerializationEvents.sennaHostDeserialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaHostDeserialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaHostDeserialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaHostDeserialized
    target = SennaHostTarget()
