"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorMetadataErrors.protocolMonitorMetadataError import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolMonitorMetadataError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolMonitorMetadataError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolMonitorMetadataError
    target = ProtocolMonitorTarget()
