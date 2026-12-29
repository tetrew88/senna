"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorOperationErrors.failedStartModMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedStartModMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedStartModMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedStartModMonitor
    target = ModMonitorTarget()
