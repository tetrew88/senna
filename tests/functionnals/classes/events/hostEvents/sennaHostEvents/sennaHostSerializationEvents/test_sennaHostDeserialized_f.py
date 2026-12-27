"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostSerializationEvents.sennaHostDeserialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaHostDeserialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaHostDeserialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaHostDeserialized
    target = SennaHostTarget()
