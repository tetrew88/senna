"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorMetadataErrors.failedUpdateDomicileMonitorExtraData import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateDomicileMonitorExtraData_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateDomicileMonitorExtraData

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateDomicileMonitorExtraData
    target = DomicileMonitorTarget()