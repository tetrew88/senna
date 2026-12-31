"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorMetadataEvents.protocolMonitorDescriptionUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolMonitorDescriptionUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolMonitorDescriptionUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolMonitorDescriptionUpdated
    target = ProtocolMonitorTarget()
