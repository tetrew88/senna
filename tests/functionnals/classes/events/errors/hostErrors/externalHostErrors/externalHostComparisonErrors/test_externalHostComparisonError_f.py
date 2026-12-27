"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostComparisonErrors.externalHostComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalHostComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalHostComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalHostComparisonError
    target = ExternalHostTarget()
