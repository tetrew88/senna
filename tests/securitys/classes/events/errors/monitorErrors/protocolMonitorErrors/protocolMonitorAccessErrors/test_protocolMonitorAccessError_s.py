"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorAccessErrors.protocolMonitorAccessError import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolMonitorAccessError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolMonitorAccessError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolMonitorAccessError
    target = ProtocolMonitorTarget()
