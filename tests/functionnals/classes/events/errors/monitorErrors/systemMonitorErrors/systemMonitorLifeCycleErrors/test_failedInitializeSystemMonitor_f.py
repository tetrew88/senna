"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorLifeCycleErrors.failedInitializeSystemMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInitializeSystemMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInitializeSystemMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInitializeSystemMonitor
    target = SystemMonitorTarget()
