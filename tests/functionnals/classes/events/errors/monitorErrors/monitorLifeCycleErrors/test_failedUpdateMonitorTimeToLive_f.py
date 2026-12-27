"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorLifeCycleErrors.failedUpdateMonitorTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateMonitorTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateMonitorTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateMonitorTimeToLive
    target = MonitorTarget()
