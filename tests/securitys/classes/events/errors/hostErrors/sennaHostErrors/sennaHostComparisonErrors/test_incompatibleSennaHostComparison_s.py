"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostComparisonErrors.incompatibleSennaHostComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatibleSennaHostComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatibleSennaHostComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatibleSennaHostComparison
    target = SennaHostTarget()
