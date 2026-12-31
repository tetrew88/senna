"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorTagsEvents.protocolMonitorTagRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolMonitorTagRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolMonitorTagRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolMonitorTagRemoved
    target = ProtocolMonitorTarget()
