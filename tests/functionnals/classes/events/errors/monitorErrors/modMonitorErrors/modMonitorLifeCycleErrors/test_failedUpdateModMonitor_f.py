"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorLifeCycleErrors.failedUpdateModMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateModMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateModMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateModMonitor
    target = ModMonitorTarget()
