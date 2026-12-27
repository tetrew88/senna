"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorLifeCycleErrors.failedCloneMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCloneMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCloneMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCloneMonitor
    target = MonitorTarget()
