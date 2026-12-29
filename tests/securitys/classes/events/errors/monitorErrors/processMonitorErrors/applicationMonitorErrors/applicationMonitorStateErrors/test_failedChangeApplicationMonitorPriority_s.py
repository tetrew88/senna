"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorStateErrors.failedChangeApplicationMonitorPriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeApplicationMonitorPriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeApplicationMonitorPriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeApplicationMonitorPriority
    target = ApplicationMonitorTarget()
