"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorLifeCycleErrors.failedUpdateMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateMonitor
    target = MonitorTarget()
