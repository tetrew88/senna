"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorLifeCycleErrors.failedCreateMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreateMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreateMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreateMonitor
    target = MonitorTarget()
