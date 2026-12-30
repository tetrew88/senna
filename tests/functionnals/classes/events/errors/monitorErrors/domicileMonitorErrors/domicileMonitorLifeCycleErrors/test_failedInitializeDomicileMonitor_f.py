"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorLifeCycleErrors.failedInitializeDomicileMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInitializeDomicileMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInitializeDomicileMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInitializeDomicileMonitor
    target = DomicileMonitorTarget()