"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorLifeCycleErrors.failedCreateDomicileMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreateDomicileMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreateDomicileMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreateDomicileMonitor
    target = DomicileMonitorTarget()