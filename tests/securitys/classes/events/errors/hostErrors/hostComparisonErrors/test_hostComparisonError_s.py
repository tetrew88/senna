"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostComparisonErrors.hostComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostComparisonError
    target = HostTarget()
