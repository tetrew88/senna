"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceSerializationErrors.protocolDeviceSerializationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolDeviceSerializationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolDeviceSerializationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolDeviceSerializationError
    target = ProtocolDeviceTarget()