"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientComparisonErrors.incompatibleNetworkClientComparison import *
from tests.commons.commonTargetEventTests_f import *

class Test_incompatibleNetworkClientComparison_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the IncompatibleNetworkClientComparison

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = IncompatibleNetworkClientComparison
    target = NetworkClientTarget()
