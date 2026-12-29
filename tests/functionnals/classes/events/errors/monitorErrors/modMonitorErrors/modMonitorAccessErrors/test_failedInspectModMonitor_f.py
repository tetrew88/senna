"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorAccessErrors.failedInspectModMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInspectModMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInspectModMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInspectModMonitor
    target = ModMonitorTarget()
