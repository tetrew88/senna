"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorTagsErrors.failedRemoveDomicileMonitorTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveDomicileMonitorTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveDomicileMonitorTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveDomicileMonitorTag
    target = DomicileMonitorTarget()