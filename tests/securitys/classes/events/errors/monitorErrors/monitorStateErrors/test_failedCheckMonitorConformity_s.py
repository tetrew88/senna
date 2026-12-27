"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorStateErrors.failedCheckMonitorConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckMonitorConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckMonitorConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckMonitorConformity
    target = MonitorTarget()
