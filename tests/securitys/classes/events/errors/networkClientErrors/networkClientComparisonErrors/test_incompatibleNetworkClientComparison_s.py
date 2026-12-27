"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientComparisonErrors.incompatibleNetworkClientComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatibleNetworkClientComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatibleNetworkClientComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatibleNetworkClientComparison
    target = NetworkClientTarget()
