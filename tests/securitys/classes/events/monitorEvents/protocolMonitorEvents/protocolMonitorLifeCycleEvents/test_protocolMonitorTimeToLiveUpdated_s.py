"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorLifeCycleEvents.protocolMonitorTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolMonitorTimeToLiveUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolMonitorTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolMonitorTimeToLiveUpdated
    target = ProtocolMonitorTarget()
