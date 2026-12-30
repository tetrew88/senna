"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceSerializationErrors.protocolDeviceSerializationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolDeviceSerializationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolDeviceSerializationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolDeviceSerializationError
    target = ProtocolDeviceTarget()