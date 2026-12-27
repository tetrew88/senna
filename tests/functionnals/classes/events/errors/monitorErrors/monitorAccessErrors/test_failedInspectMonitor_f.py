"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorAccessErrors.failedInspectMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInspectMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInspectMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInspectMonitor
    target = MonitorTarget()
