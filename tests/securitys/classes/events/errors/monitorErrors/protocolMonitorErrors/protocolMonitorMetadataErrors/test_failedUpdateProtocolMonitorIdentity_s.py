"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorMetadataErrors.failedUpdateProtocolMonitorIdentity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateProtocolMonitorIdentity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateProtocolMonitorIdentity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateProtocolMonitorIdentity
    target = ProtocolMonitorTarget()
