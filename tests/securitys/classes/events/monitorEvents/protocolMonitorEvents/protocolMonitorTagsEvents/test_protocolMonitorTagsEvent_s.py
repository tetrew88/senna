"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorTagsEvents.protocolMonitorTagsEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolMonitorTagsEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolMonitorTagsEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolMonitorTagsEvent
    target = ProtocolMonitorTarget()
