"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorStorageErrors.failedSaveDomicileMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSaveDomicileMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSaveDomicileMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSaveDomicileMonitor
    target = DomicileMonitorTarget()