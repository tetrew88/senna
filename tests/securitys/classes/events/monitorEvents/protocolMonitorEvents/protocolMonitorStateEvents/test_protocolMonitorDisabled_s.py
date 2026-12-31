"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorStateEvents.protocolMonitorDisabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolMonitorDisabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolMonitorDisabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolMonitorDisabled
    target = ProtocolMonitorTarget()
