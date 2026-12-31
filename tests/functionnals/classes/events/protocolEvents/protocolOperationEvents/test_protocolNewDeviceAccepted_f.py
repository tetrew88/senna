"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolOperationEvents.protocolNewDeviceAccepted import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolNewDeviceAccepted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolNewDeviceAccepted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolNewDeviceAccepted
    target = ProtocolTarget()