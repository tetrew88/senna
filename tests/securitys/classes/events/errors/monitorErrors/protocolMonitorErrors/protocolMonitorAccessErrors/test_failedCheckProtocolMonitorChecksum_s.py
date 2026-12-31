"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorAccessErrors.failedCheckProtocolMonitorChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckProtocolMonitorChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckProtocolMonitorChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckProtocolMonitorChecksum
    target = ProtocolMonitorTarget()
