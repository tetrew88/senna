"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorTagsEvents.protocolMonitorTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolMonitorTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolMonitorTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolMonitorTagsUpdated
    target = ProtocolMonitorTarget()
