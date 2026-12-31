"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorMetadataErrors.failedUpdateProtocolMonitorDescription import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateProtocolMonitorDescription_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateProtocolMonitorDescription

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateProtocolMonitorDescription
    target = ProtocolMonitorTarget()
