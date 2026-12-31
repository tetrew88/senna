"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorStateEvents.protocolMonitorModificationDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolMonitorModificationDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolMonitorModificationDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolMonitorModificationDenied
    target = ProtocolMonitorTarget()
