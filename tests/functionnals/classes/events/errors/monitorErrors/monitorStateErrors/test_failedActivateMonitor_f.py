"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorStateErrors.failedActivateMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedActivateMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedActivateMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedActivateMonitor
    target = MonitorTarget()
