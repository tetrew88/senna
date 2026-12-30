"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceStateEvents.protocolDevicePriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolDevicePriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolDevicePriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolDevicePriorityChanged
    target = ProtocolDeviceTarget()