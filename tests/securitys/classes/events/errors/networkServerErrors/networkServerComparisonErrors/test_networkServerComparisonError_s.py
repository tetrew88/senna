"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerComparisonErrors.networkServerComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkServerComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkServerComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkServerComparisonError
    target = NetworkServerTarget()
