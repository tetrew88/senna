"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorOperationErrors.failedCheckProtocols import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckProtocols_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckProtocols

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckProtocols
    target = ProtocolMonitorTarget()
