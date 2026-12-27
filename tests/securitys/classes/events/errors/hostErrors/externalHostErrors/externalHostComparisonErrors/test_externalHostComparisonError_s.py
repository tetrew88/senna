"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostComparisonErrors.externalHostComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalHostComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalHostComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalHostComparisonError
    target = ExternalHostTarget()
