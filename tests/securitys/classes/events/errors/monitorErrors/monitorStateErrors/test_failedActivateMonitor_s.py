"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorStateErrors.failedActivateMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedActivateMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedActivateMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedActivateMonitor
    target = MonitorTarget()
