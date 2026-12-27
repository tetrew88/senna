"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostStateErrors.sennaHostStateError import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaHostStateError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaHostStateError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaHostStateError
    target = SennaHostTarget()
