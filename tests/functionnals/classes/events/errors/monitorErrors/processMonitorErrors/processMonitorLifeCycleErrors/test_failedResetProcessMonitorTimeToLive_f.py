"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorLifeCycleErrors.failedResetProcessMonitorTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResetProcessMonitorTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResetProcessMonitorTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedResetProcessMonitorTimeToLive
    target = ProcessMonitorTarget()
