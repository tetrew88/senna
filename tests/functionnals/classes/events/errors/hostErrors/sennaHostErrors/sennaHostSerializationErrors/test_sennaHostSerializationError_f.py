"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostSerializationErrors.sennaHostSerializationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaHostSerializationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaHostSerializationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaHostSerializationError
    target = SennaHostTarget()
