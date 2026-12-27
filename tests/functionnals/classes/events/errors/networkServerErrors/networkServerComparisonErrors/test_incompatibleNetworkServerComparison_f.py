"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerComparisonErrors.incompatibleNetworkServerComparison import *
from tests.commons.commonTargetEventTests_f import *

class Test_incompatibleNetworkServerComparison_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the IncompatibleNetworkServerComparison

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = IncompatibleNetworkServerComparison
    target = NetworkServerTarget()
