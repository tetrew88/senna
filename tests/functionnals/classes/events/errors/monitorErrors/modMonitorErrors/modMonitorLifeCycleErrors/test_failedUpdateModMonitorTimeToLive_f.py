"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorLifeCycleErrors.failedUpdateModMonitorTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateModMonitorTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateModMonitorTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateModMonitorTimeToLive
    target = ModMonitorTarget()
