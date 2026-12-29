"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorLifeCycleErrors.failedResetApplicationMonitorTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResetApplicationMonitorTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResetApplicationMonitorTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedResetApplicationMonitorTimeToLive
    target = ApplicationMonitorTarget()
