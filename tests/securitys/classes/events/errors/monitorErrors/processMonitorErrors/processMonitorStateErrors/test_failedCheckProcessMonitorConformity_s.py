"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorStateErrors.failedCheckProcessMonitorConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckProcessMonitorConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckProcessMonitorConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckProcessMonitorConformity
    target = ProcessMonitorTarget()
