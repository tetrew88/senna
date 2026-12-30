"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorStateErrors.failedUnlockDomicileMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnlockDomicileMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnlockDomicileMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnlockDomicileMonitor
    target = DomicileMonitorTarget()