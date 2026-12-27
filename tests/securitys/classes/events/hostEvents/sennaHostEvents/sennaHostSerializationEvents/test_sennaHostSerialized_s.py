"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostSerializationEvents.sennaHostSerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaHostSerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaHostSerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaHostSerialized
    target = SennaHostTarget()
