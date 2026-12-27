"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorLifeCycleErrors.failedResetSystemMonitorTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResetSystemMonitorTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResetSystemMonitorTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedResetSystemMonitorTimeToLive
    target = SystemMonitorTarget()
