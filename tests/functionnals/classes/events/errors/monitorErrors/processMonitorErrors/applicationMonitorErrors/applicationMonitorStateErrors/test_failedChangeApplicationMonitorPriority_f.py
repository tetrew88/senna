"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorStateErrors.failedChangeApplicationMonitorPriority import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeApplicationMonitorPriority_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeApplicationMonitorPriority

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeApplicationMonitorPriority
    target = ApplicationMonitorTarget()
