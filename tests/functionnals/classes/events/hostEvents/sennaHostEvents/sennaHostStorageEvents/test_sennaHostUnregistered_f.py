"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostStorageEvents.sennaHostUnregistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaHostUnregistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaHostUnregistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaHostUnregistered
    target = SennaHostTarget()
