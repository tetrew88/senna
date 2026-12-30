"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorLifeCycleErrors.failedUpdateDomicileMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateDomicileMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateDomicileMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateDomicileMonitor
    target = DomicileMonitorTarget()