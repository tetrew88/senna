"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolOperationEvents.protocolNewDeviceRefused import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolNewDeviceRefused_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolNewDeviceRefused

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolNewDeviceRefused
    target = ProtocolTarget()