"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostAccessErrors.sennaHostAccessError import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaHostAccessError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaHostAccessError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaHostAccessError
    target = SennaHostTarget()
