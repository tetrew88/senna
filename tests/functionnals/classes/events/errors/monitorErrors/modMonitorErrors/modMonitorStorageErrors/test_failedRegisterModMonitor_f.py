"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorStorageErrors.failedRegisterModMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRegisterModMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRegisterModMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRegisterModMonitor
    target = ModMonitorTarget()
