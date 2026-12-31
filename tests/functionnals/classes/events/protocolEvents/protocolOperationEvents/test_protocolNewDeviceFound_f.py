"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolOperationEvents.protocolNewDeviceFound import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolNewDeviceFound_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolNewDeviceFound

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolNewDeviceFound
    target = ProtocolTarget()