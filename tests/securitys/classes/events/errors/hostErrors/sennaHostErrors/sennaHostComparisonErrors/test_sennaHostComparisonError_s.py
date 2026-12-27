"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostComparisonErrors.sennaHostComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaHostComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaHostComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaHostComparisonError
    target = SennaHostTarget()
