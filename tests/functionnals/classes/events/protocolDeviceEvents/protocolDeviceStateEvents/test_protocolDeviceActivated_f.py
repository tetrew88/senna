"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceStateEvents.protocolDeviceActivated import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolDeviceActivated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolDeviceActivated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolDeviceActivated
    target = ProtocolDeviceTarget()