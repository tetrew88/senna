"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorStateErrors.failedCheckApplicationMonitorConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckApplicationMonitorConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckApplicationMonitorConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckApplicationMonitorConformity
    target = ApplicationMonitorTarget()
