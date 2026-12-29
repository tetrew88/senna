"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorLifeCycleErrors.failedUpdateModMonitorTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateModMonitorTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateModMonitorTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateModMonitorTimeToLive
    target = ModMonitorTarget()
