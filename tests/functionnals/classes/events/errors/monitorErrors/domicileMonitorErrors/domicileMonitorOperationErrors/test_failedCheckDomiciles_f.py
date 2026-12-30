"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorOperationErrors.failedCheckDomiciles import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckDomiciles_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckDomiciles

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckDomiciles
    target = DomicileMonitorTarget()