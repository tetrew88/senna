"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorStorageErrors.failedLoadDomicileMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLoadDomicileMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLoadDomicileMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLoadDomicileMonitor
    target = DomicileMonitorTarget()