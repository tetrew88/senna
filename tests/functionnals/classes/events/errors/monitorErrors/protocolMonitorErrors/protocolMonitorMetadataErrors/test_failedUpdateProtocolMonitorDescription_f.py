"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorMetadataErrors.failedUpdateProtocolMonitorDescription import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateProtocolMonitorDescription_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateProtocolMonitorDescription

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateProtocolMonitorDescription
    target = ProtocolMonitorTarget()
