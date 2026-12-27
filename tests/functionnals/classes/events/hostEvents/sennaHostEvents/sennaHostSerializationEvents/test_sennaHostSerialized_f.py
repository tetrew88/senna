"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostSerializationEvents.sennaHostSerialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaHostSerialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaHostSerialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaHostSerialized
    target = SennaHostTarget()
