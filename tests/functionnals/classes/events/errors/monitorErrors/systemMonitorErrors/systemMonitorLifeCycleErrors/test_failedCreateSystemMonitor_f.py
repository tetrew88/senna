"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorLifeCycleErrors.failedCreateSystemMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreateSystemMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreateSystemMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreateSystemMonitor
    target = SystemMonitorTarget()
