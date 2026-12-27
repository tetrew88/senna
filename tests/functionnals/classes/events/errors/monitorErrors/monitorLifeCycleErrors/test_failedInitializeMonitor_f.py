"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorLifeCycleErrors.failedInitializeMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInitializeMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInitializeMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInitializeMonitor
    target = MonitorTarget()
