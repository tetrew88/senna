"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorComparisonErrors.userMonitorComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_userMonitorComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserMonitorComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserMonitorComparisonError
    target = UserMonitorTarget()
