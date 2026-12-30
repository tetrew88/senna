"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorStateErrors.failedChangeDomicileMonitorPriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeDomicileMonitorPriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeDomicileMonitorPriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeDomicileMonitorPriority
    target = DomicileMonitorTarget()