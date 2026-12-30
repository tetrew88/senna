"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceSerializationEvents.protocolDeviceDeserialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolDeviceDeserialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolDeviceDeserialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolDeviceDeserialized
    target = ProtocolDeviceTarget()