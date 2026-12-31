"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorAccessErrors.failedCheckProtocolMonitorChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckProtocolMonitorChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckProtocolMonitorChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckProtocolMonitorChecksum
    target = ProtocolMonitorTarget()
