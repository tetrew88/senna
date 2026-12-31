"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorTagsEvents.protocolMonitorTagsUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolMonitorTagsUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolMonitorTagsUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolMonitorTagsUpdated
    target = ProtocolMonitorTarget()
