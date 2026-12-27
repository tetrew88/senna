"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorStateErrors.failedCheckSystemMonitorConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckSystemMonitorConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckSystemMonitorConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckSystemMonitorConformity
    target = SystemMonitorTarget()
