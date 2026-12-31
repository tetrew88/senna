"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolOperationEvents.protocolNewDeviceRefused import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolNewDeviceRefused_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolNewDeviceRefused

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolNewDeviceRefused
    target = ProtocolTarget()