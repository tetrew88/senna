"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceOperationErrors.failedLinkProtocolDevice import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLinkProtocolDevice_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLinkProtocolDevice

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLinkProtocolDevice
    target = ProtocolDeviceTarget()