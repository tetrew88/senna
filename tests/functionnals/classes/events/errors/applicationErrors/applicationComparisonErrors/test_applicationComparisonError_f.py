"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationComparisonErrors.applicationComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationComparisonError
    target = ApplicationTarget()
