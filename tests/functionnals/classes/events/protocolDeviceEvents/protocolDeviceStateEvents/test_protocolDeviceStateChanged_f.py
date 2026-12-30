"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceStateEvents.protocolDeviceStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolDeviceStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolDeviceStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolDeviceStateChanged
    target = ProtocolDeviceTarget()