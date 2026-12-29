"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorLifeCycleErrors.failedCloneModMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCloneModMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCloneModMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCloneModMonitor
    target = ModMonitorTarget()
