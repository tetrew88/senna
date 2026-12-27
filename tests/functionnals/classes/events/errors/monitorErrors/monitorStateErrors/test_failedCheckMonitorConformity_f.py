"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorStateErrors.failedCheckMonitorConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckMonitorConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckMonitorConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckMonitorConformity
    target = MonitorTarget()
