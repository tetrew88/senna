"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorMetadataErrors.failedUpdateProtocolMonitorSourceName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateProtocolMonitorSourceName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateProtocolMonitorSourceName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateProtocolMonitorSourceName
    target = ProtocolMonitorTarget()
