"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceOperationErrors.failedUnlinkProtocolDevice import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnlinkProtocolDevice_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnlinkProtocolDevice

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnlinkProtocolDevice
    target = ProtocolDeviceTarget()