"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorLifeCycleErrors.failedCloneDomicileMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCloneDomicileMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCloneDomicileMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCloneDomicileMonitor
    target = DomicileMonitorTarget()