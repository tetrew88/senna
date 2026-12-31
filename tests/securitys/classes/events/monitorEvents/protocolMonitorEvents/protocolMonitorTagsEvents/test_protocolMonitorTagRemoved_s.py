"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorTagsEvents.protocolMonitorTagRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolMonitorTagRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolMonitorTagRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolMonitorTagRemoved
    target = ProtocolMonitorTarget()
