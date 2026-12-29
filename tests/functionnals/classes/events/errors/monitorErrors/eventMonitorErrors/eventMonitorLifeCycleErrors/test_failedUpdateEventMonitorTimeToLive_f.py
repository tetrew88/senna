"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorLifeCycleErrors.failedUpdateEventMonitorTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateEventMonitorTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateEventMonitorTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateEventMonitorTimeToLive
    target = EventMonitorTarget()
