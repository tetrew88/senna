"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorLifeCycleErrors.failedResetModMonitorTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResetModMonitorTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResetModMonitorTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResetModMonitorTimeToLive
    target = ModMonitorTarget()
