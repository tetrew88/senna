"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processComparisonErrors.processComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_processComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessComparisonError
    target = ProcessTarget()
