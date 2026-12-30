"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorStateErrors.failedLockDomicileMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLockDomicileMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLockDomicileMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLockDomicileMonitor
    target = DomicileMonitorTarget()