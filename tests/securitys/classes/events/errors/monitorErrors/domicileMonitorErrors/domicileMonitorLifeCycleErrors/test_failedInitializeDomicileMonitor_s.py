"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorLifeCycleErrors.failedInitializeDomicileMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInitializeDomicileMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInitializeDomicileMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInitializeDomicileMonitor
    target = DomicileMonitorTarget()