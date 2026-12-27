"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorLifeCycleErrors.failedUpdateProcessMonitorTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateProcessMonitorTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateProcessMonitorTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateProcessMonitorTimeToLive
    target = ProcessMonitorTarget()
