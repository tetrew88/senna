"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorStorageErrors.failedSaveMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSaveMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSaveMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSaveMonitor
    target = MonitorTarget()
