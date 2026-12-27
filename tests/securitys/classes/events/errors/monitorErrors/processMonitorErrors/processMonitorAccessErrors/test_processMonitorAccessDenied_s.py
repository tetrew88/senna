"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorAccessErrors.processMonitorAccessDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_processMonitorAccessDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessMonitorAccessDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessMonitorAccessDenied
    target = ProcessMonitorTarget()
