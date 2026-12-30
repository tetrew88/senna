"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorStateErrors.failedCheckDomicileMonitorConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckDomicileMonitorConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckDomicileMonitorConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckDomicileMonitorConformity
    target = DomicileMonitorTarget()