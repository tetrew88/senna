"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostError import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaHostError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaHostError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaHostError
    target = SennaHostTarget()
