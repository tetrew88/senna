"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorMetadataEvents.protocolMonitorDescriptionUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolMonitorDescriptionUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolMonitorDescriptionUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolMonitorDescriptionUpdated
    target = ProtocolMonitorTarget()
