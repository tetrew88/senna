"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorStorageErrors.failedLoadEventMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLoadEventMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLoadEventMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLoadEventMonitor
    target = EventMonitorTarget()
