"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorMetadataEvents.protocolMonitorExtraDataUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolMonitorExtraDataUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolMonitorExtraDataUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolMonitorExtraDataUpdated
    target = ProtocolMonitorTarget()
