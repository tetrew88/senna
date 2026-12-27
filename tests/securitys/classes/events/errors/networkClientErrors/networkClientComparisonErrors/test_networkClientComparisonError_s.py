"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientComparisonErrors.networkClientComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkClientComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkClientComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkClientComparisonError
    target = NetworkClientTarget()
