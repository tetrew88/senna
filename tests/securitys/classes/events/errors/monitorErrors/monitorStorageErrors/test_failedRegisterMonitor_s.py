"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorStorageErrors.failedRegisterMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRegisterMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRegisterMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRegisterMonitor
    target = MonitorTarget()
