"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorLifeCycleErrors.failedUpdateSystemMonitorTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateSystemMonitorTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateSystemMonitorTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateSystemMonitorTimeToLive
    target = SystemMonitorTarget()
