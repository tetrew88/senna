"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorLifeCycleErrors.failedCreateModMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCreateModMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCreateModMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCreateModMonitor
    target = ModMonitorTarget()
