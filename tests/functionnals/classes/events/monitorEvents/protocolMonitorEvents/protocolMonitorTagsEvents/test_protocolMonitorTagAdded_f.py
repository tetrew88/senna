"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorTagsEvents.protocolMonitorTagAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolMonitorTagAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolMonitorTagAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolMonitorTagAdded
    target = ProtocolMonitorTarget()
