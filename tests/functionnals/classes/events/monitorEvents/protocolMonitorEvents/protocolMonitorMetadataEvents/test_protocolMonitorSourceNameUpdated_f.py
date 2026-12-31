"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorMetadataEvents.protocolMonitorSourceNameUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolMonitorSourceNameUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolMonitorSourceNameUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolMonitorSourceNameUpdated
    target = ProtocolMonitorTarget()
