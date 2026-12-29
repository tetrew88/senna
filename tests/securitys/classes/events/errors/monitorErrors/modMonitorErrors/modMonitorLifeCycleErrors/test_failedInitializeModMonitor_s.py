"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorLifeCycleErrors.failedInitializeModMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInitializeModMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInitializeModMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInitializeModMonitor
    target = ModMonitorTarget()
