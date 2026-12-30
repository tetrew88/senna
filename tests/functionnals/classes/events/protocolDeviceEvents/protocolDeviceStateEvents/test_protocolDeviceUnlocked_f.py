"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceStateEvents.protocolDeviceUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolDeviceUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolDeviceUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolDeviceUnlocked
    target = ProtocolDeviceTarget()