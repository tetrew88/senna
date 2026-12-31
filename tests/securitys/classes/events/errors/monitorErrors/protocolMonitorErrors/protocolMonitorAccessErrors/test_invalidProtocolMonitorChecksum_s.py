"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorAccessErrors.invalidProtocolMonitorChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidProtocolMonitorChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidProtocolMonitorChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidProtocolMonitorChecksum
    target = ProtocolMonitorTarget()
