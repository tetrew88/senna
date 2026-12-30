"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorLifeCycleErrors.failedCreateDomicileMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCreateDomicileMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCreateDomicileMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCreateDomicileMonitor
    target = DomicileMonitorTarget()