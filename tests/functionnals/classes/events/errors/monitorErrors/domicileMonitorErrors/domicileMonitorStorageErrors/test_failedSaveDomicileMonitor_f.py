"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorStorageErrors.failedSaveDomicileMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSaveDomicileMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSaveDomicileMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSaveDomicileMonitor
    target = DomicileMonitorTarget()