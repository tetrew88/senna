"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorStorageErrors.failedLoadDomicileMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLoadDomicileMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLoadDomicileMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLoadDomicileMonitor
    target = DomicileMonitorTarget()