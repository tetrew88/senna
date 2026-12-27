"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorStorageErrors.failedRegisterMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRegisterMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRegisterMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRegisterMonitor
    target = MonitorTarget()
