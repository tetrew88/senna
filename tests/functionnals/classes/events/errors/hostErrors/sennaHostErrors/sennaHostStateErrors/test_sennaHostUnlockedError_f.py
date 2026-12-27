"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostStateErrors.sennaHostUnlockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaHostUnlockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaHostUnlockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaHostUnlockedError
    target = SennaHostTarget()
