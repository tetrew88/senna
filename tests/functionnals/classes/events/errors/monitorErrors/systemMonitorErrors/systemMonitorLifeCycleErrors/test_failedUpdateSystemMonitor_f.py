"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorLifeCycleErrors.failedUpdateSystemMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateSystemMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateSystemMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateSystemMonitor
    target = SystemMonitorTarget()
