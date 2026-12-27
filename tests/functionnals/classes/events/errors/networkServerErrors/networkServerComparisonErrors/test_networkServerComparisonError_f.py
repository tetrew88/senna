"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerComparisonErrors.networkServerComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkServerComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkServerComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkServerComparisonError
    target = NetworkServerTarget()
