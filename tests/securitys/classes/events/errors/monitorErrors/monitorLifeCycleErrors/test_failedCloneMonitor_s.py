"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorLifeCycleErrors.failedCloneMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCloneMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCloneMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCloneMonitor
    target = MonitorTarget()
