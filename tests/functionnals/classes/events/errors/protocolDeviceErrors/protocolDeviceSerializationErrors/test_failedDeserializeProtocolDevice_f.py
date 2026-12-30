"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceSerializationErrors.failedDeserializeProtocolDevice import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeserializeProtocolDevice_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeserializeProtocolDevice

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeserializeProtocolDevice
    target = ProtocolDeviceTarget()