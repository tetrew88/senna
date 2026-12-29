"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorStorageErrors.failedRegisterEventMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRegisterEventMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRegisterEventMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRegisterEventMonitor
    target = EventMonitorTarget()
