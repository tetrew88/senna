"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostComparisonErrors.sennaHostComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaHostComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaHostComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaHostComparisonError
    target = SennaHostTarget()
