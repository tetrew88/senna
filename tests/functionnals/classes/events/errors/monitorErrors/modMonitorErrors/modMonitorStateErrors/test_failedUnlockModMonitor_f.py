"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorStateErrors.failedUnlockModMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnlockModMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnlockModMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnlockModMonitor
    target = ModMonitorTarget()
