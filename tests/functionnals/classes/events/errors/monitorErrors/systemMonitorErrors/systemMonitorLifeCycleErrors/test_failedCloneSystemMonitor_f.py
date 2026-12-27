"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorLifeCycleErrors.failedCloneSystemMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCloneSystemMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCloneSystemMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCloneSystemMonitor
    target = SystemMonitorTarget()
