"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorLifeCycleErrors.failedUpdateMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateMonitor
    target = MonitorTarget()
