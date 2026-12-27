"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostComparisonErrors.hostComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostComparisonError
    target = HostTarget()
