"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorStateErrors.failedUnlockApplicationMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnlockApplicationMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnlockApplicationMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnlockApplicationMonitor
    target = ApplicationMonitorTarget()
