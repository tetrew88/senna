"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorStateEvents.protocolMonitorActivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolMonitorActivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolMonitorActivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolMonitorActivated
    target = ProtocolMonitorTarget()
