"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorStorageEvents.protocolMonitorLoaded import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolMonitorLoaded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolMonitorLoaded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolMonitorLoaded
    target = ProtocolMonitorTarget()
