"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentComparisonErrors.systemComponentComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemComponentComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemComponentComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemComponentComparisonError
    target = SystemComponentTarget()
