"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorLifeCycleErrors.failedResetApplicationMonitorTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResetApplicationMonitorTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResetApplicationMonitorTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResetApplicationMonitorTimeToLive
    target = ApplicationMonitorTarget()
