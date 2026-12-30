"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorStateErrors.failedUnlockDomicileMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnlockDomicileMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnlockDomicileMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnlockDomicileMonitor
    target = DomicileMonitorTarget()