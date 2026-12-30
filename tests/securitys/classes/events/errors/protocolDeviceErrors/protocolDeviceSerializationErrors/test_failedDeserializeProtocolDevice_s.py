"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceSerializationErrors.failedDeserializeProtocolDevice import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeserializeProtocolDevice_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeserializeProtocolDevice

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeserializeProtocolDevice
    target = ProtocolDeviceTarget()