"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorMetadataEvents.protocolMonitorExtraDataUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolMonitorExtraDataUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolMonitorExtraDataUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolMonitorExtraDataUpdated
    target = ProtocolMonitorTarget()
