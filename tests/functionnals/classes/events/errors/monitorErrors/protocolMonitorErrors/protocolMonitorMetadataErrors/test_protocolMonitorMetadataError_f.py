"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorMetadataErrors.protocolMonitorMetadataError import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolMonitorMetadataError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolMonitorMetadataError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolMonitorMetadataError
    target = ProtocolMonitorTarget()
