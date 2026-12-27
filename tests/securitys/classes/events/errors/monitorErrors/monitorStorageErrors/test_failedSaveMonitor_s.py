"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorStorageErrors.failedSaveMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSaveMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSaveMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSaveMonitor
    target = MonitorTarget()
