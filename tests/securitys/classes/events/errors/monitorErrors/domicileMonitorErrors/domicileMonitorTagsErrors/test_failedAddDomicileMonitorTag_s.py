"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorTagsErrors.failedAddDomicileMonitorTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddDomicileMonitorTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddDomicileMonitorTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddDomicileMonitorTag
    target = DomicileMonitorTarget()