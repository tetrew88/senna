"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorLifeCycleErrors.failedResetProcessMonitorTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResetProcessMonitorTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResetProcessMonitorTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResetProcessMonitorTimeToLive
    target = ProcessMonitorTarget()
