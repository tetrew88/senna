"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorTagsErrors.failedAddProtocolMonitorTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddProtocolMonitorTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddProtocolMonitorTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddProtocolMonitorTag
    target = ProtocolMonitorTarget()
