"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorLifeCycleEvents.protocolMonitorTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolMonitorTimeToLiveResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolMonitorTimeToLiveResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolMonitorTimeToLiveResetted
    target = ProtocolMonitorTarget()
