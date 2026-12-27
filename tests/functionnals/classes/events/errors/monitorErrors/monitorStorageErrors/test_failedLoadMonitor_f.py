"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorStorageErrors.failedLoadMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLoadMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLoadMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLoadMonitor
    target = MonitorTarget()
