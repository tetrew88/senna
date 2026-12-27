"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorAccessErrors.processMonitorAccessError import *
from tests.commons.commonTargetEventTests_s import *

class Test_processMonitorAccessError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessMonitorAccessError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessMonitorAccessError
    target = ProcessMonitorTarget()
