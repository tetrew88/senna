"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorStateErrors.failedDisableMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDisableMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDisableMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDisableMonitor
    target = MonitorTarget()
