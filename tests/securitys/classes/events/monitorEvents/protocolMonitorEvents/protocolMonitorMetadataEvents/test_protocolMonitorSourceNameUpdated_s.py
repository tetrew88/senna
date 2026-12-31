"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorMetadataEvents.protocolMonitorSourceNameUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolMonitorSourceNameUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolMonitorSourceNameUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolMonitorSourceNameUpdated
    target = ProtocolMonitorTarget()
