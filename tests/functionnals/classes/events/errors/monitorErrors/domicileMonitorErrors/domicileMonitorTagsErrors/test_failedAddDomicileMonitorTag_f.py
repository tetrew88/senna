"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorTagsErrors.failedAddDomicileMonitorTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddDomicileMonitorTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddDomicileMonitorTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddDomicileMonitorTag
    target = DomicileMonitorTarget()