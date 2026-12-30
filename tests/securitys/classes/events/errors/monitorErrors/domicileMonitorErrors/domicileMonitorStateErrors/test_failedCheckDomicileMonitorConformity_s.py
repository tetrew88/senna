"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorStateErrors.failedCheckDomicileMonitorConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckDomicileMonitorConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckDomicileMonitorConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckDomicileMonitorConformity
    target = DomicileMonitorTarget()