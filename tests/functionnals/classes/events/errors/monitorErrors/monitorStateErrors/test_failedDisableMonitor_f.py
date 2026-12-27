"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorStateErrors.failedDisableMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDisableMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDisableMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDisableMonitor
    target = MonitorTarget()
