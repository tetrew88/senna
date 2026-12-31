"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorTagsEvents.protocolMonitorTagAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolMonitorTagAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolMonitorTagAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolMonitorTagAdded
    target = ProtocolMonitorTarget()
