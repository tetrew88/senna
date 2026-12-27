"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostStorageEvents.sennaHostUnregistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaHostUnregistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaHostUnregistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaHostUnregistered
    target = SennaHostTarget()
