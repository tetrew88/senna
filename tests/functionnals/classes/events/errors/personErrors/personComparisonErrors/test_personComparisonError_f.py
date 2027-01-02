"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personComparisonErrors.personComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_personComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonComparisonError
    target = PersonTarget()
