"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorOperationErrors.failedStartDomicileMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedStartDomicileMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedStartDomicileMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedStartDomicileMonitor
    target = DomicileMonitorTarget()