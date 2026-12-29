"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorStateErrors.failedDisableModMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDisableModMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDisableModMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDisableModMonitor
    target = ModMonitorTarget()
