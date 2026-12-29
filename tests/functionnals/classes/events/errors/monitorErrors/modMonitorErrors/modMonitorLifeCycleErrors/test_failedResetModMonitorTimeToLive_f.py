"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorLifeCycleErrors.failedResetModMonitorTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResetModMonitorTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResetModMonitorTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedResetModMonitorTimeToLive
    target = ModMonitorTarget()
