"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorStateErrors.failedChangeMonitorPriority import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeMonitorPriority_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeMonitorPriority

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeMonitorPriority
    target = MonitorTarget()
