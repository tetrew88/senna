"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorOperationErrors.failedCheckDomiciles import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckDomiciles_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckDomiciles

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckDomiciles
    target = DomicileMonitorTarget()