"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorAccessErrors.invalidProtocolMonitorChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidProtocolMonitorChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidProtocolMonitorChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidProtocolMonitorChecksum
    target = ProtocolMonitorTarget()
