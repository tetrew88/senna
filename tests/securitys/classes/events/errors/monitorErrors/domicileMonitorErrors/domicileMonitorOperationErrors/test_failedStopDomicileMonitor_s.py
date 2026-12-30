"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorOperationErrors.failedStopDomicileMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedStopDomicileMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedStopDomicileMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedStopDomicileMonitor
    target = DomicileMonitorTarget()