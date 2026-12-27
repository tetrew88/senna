"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostComparisonErrors.incompatibleSennaHostComparison import *
from tests.commons.commonTargetEventTests_f import *

class Test_incompatibleSennaHostComparison_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the IncompatibleSennaHostComparison

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = IncompatibleSennaHostComparison
    target = SennaHostTarget()
