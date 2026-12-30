"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorLifeCycleErrors.failedCloneDomicileMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCloneDomicileMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCloneDomicileMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCloneDomicileMonitor
    target = DomicileMonitorTarget()