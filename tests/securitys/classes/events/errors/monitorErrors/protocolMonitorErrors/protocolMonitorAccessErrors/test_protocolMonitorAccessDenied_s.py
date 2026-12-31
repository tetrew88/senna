"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorAccessErrors.protocolMonitorAccessDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolMonitorAccessDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolMonitorAccessDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolMonitorAccessDenied
    target = ProtocolMonitorTarget()
