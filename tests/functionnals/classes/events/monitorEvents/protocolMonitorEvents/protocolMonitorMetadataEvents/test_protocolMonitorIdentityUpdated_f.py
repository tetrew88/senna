"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorMetadataEvents.protocolMonitorIdentityUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolMonitorIdentityUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolMonitorIdentityUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolMonitorIdentityUpdated
    target = ProtocolMonitorTarget()
