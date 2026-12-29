"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorStateErrors.failedChangeEventMonitorPriority import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeEventMonitorPriority_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeEventMonitorPriority

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeEventMonitorPriority
    target = EventMonitorTarget()
