"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorStateErrors.failedUnlockMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnlockMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnlockMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnlockMonitor
    target = MonitorTarget()
