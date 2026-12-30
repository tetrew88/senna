"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorMetadataErrors.failedUpdateDomicileMonitorDescription import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateDomicileMonitorDescription_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateDomicileMonitorDescription

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateDomicileMonitorDescription
    target = DomicileMonitorTarget()