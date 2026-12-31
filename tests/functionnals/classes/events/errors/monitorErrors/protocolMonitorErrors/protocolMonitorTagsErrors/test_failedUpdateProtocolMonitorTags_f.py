"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorTagsErrors.failedUpdateProtocolMonitorTags import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateProtocolMonitorTags_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateProtocolMonitorTags

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateProtocolMonitorTags
    target = ProtocolMonitorTarget()
