"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorStateErrors.failedDisableProcessMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDisableProcessMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDisableProcessMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDisableProcessMonitor
    target = ProcessMonitorTarget()
