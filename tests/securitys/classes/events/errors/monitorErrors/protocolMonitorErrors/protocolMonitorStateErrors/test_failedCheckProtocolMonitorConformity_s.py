"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorStateErrors.failedCheckProtocolMonitorConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckProtocolMonitorConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckProtocolMonitorConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckProtocolMonitorConformity
    target = ProtocolMonitorTarget()
