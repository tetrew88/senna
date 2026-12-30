"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceStateEvents.protocolDeviceDisabled import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolDeviceDisabled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolDeviceDisabled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolDeviceDisabled
    target = ProtocolDeviceTarget()