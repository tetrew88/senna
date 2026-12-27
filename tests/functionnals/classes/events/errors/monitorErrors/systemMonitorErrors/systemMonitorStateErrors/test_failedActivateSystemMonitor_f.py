"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorStateErrors.failedActivateSystemMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedActivateSystemMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedActivateSystemMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedActivateSystemMonitor
    target = SystemMonitorTarget()
