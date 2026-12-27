"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostStateErrors.sennaHostUnlockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaHostUnlockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaHostUnlockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaHostUnlockedError
    target = SennaHostTarget()
