"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceSerializationEvents.protocolDeviceSerialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolDeviceSerialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolDeviceSerialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolDeviceSerialized
    target = ProtocolDeviceTarget()