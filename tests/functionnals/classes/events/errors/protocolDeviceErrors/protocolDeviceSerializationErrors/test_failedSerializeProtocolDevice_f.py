"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceSerializationErrors.failedSerializeProtocolDevice import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializeProtocolDevice_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializeProtocolDevice

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializeProtocolDevice
    target = ProtocolDeviceTarget()