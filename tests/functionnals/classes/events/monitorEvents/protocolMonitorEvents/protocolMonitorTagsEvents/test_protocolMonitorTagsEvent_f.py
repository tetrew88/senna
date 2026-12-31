"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorTagsEvents.protocolMonitorTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolMonitorTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolMonitorTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolMonitorTagsEvent
    target = ProtocolMonitorTarget()
