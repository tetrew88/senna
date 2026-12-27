"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorComparisonErrors.processMonitorComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_processMonitorComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessMonitorComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessMonitorComparisonError
    target = ProcessMonitorTarget()
