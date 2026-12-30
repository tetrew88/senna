"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceAccessEvents.protocolDeviceAccessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolDeviceAccessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolDeviceAccessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolDeviceAccessEvent
    target = ProtocolDeviceTarget()