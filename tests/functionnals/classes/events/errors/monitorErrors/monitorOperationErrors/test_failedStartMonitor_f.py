"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorOperationErrors.failedStartMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedStartMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedStartMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedStartMonitor
    target = MonitorTarget()
