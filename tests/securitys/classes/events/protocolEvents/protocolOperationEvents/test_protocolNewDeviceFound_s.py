"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolOperationEvents.protocolNewDeviceFound import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolNewDeviceFound_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolNewDeviceFound

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolNewDeviceFound
    target = ProtocolTarget()