"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorLifeCycleErrors.failedResetSystemMonitorTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResetSystemMonitorTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResetSystemMonitorTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResetSystemMonitorTimeToLive
    target = SystemMonitorTarget()
