"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorTagsErrors.failedUpdateProtocolMonitorTags import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateProtocolMonitorTags_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateProtocolMonitorTags

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateProtocolMonitorTags
    target = ProtocolMonitorTarget()
