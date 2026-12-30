"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorAccessErrors.failedInspectDomicileMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInspectDomicileMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInspectDomicileMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInspectDomicileMonitor
    target = DomicileMonitorTarget()