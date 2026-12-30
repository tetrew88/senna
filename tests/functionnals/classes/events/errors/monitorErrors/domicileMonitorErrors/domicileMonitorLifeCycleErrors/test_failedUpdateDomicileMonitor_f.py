"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorLifeCycleErrors.failedUpdateDomicileMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateDomicileMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateDomicileMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateDomicileMonitor
    target = DomicileMonitorTarget()