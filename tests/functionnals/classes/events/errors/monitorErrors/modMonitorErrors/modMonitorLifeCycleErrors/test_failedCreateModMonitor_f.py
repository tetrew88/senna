"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorLifeCycleErrors.failedCreateModMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreateModMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreateModMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreateModMonitor
    target = ModMonitorTarget()
