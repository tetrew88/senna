"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorMetadataErrors.failedUpdateDomicileMonitorDescription import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateDomicileMonitorDescription_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateDomicileMonitorDescription

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateDomicileMonitorDescription
    target = DomicileMonitorTarget()