"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorStorageErrors.failedSaveModMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSaveModMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSaveModMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSaveModMonitor
    target = ModMonitorTarget()
