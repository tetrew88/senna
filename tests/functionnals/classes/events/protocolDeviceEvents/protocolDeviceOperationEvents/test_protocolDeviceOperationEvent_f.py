"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceOperationEvents.protocolDeviceOperationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolDeviceOperationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolDeviceOperationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolDeviceOperationEvent
    target = ProtocolDeviceTarget()