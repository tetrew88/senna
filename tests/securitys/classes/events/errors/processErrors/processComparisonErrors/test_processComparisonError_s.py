"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processComparisonErrors.processComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_processComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessComparisonError
    target = ProcessTarget()
