"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceStateEvents.protocolDeviceStateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolDeviceStateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolDeviceStateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolDeviceStateEvent
    target = ProtocolDeviceTarget()