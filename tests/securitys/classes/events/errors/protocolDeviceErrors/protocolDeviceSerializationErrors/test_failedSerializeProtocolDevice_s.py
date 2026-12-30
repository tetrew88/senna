"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceSerializationErrors.failedSerializeProtocolDevice import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSerializeProtocolDevice_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSerializeProtocolDevice

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSerializeProtocolDevice
    target = ProtocolDeviceTarget()