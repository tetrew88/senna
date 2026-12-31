"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorMetadataEvents.protocolMonitorIdentityUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolMonitorIdentityUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolMonitorIdentityUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolMonitorIdentityUpdated
    target = ProtocolMonitorTarget()
