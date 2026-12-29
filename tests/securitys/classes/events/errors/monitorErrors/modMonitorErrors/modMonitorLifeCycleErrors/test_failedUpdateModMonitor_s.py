"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorLifeCycleErrors.failedUpdateModMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateModMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateModMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateModMonitor
    target = ModMonitorTarget()
