"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorStateErrors.failedActivateModMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedActivateModMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedActivateModMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedActivateModMonitor
    target = ModMonitorTarget()
