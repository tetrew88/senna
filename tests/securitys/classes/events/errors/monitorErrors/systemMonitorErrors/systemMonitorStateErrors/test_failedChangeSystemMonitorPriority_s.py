"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorStateErrors.failedChangeSystemMonitorPriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeSystemMonitorPriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeSystemMonitorPriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeSystemMonitorPriority
    target = SystemMonitorTarget()
