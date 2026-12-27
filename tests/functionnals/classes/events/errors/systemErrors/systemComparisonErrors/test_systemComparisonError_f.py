"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComparisonErrors.systemComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemComparisonError
    target = SystemTarget()
