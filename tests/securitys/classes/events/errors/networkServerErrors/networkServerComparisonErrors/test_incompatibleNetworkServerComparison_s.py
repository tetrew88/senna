"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerComparisonErrors.incompatibleNetworkServerComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatibleNetworkServerComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatibleNetworkServerComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatibleNetworkServerComparison
    target = NetworkServerTarget()
