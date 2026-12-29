"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorLifeCycleErrors.failedUpdateApplicationMonitorTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateApplicationMonitorTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateApplicationMonitorTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateApplicationMonitorTimeToLive
    target = ApplicationMonitorTarget()
