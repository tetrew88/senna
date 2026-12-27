"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentComparisonErrors.systemComponentComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemComponentComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemComponentComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemComponentComparisonError
    target = SystemComponentTarget()
