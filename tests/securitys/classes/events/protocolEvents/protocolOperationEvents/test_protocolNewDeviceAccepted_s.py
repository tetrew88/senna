"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolOperationEvents.protocolNewDeviceAccepted import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolNewDeviceAccepted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolNewDeviceAccepted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolNewDeviceAccepted
    target = ProtocolTarget()