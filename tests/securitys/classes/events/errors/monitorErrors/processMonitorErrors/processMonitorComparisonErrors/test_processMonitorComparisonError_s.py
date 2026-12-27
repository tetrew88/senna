"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorComparisonErrors.processMonitorComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_processMonitorComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessMonitorComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessMonitorComparisonError
    target = ProcessMonitorTarget()
