"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolDeviceEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolDeviceEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolDeviceEvent
    target = ProtocolDeviceTarget()