"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorLifeCycleErrors.failedUpdateApplicationMonitorTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateApplicationMonitorTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateApplicationMonitorTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateApplicationMonitorTimeToLive
    target = ApplicationMonitorTarget()
