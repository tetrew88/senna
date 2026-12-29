"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorStateErrors.failedCheckApplicationMonitorConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckApplicationMonitorConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckApplicationMonitorConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckApplicationMonitorConformity
    target = ApplicationMonitorTarget()
