"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorStateErrors.failedDisableSystemMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDisableSystemMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDisableSystemMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDisableSystemMonitor
    target = SystemMonitorTarget()
