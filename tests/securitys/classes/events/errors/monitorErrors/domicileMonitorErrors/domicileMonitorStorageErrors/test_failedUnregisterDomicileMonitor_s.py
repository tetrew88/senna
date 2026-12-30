"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorStorageErrors.failedUnregisterDomicileMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnregisterDomicileMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnregisterDomicileMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnregisterDomicileMonitor
    target = DomicileMonitorTarget()