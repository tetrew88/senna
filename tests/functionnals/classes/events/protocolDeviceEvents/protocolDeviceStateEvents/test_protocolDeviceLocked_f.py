"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceStateEvents.protocolDeviceLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolDeviceLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolDeviceLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolDeviceLocked
    target = ProtocolDeviceTarget()