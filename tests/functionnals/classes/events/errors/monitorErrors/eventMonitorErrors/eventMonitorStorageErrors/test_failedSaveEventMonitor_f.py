"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorStorageErrors.failedSaveEventMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSaveEventMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSaveEventMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSaveEventMonitor
    target = EventMonitorTarget()
