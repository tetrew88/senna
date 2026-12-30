"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorTagsErrors.failedRemoveDomicileMonitorTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemoveDomicileMonitorTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemoveDomicileMonitorTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemoveDomicileMonitorTag
    target = DomicileMonitorTarget()