"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientComparisonErrors.networkClientComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkClientComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkClientComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkClientComparisonError
    target = NetworkClientTarget()
