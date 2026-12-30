"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceAccessEvents.protocolDeviceInspected import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolDeviceInspected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolDeviceInspected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolDeviceInspected
    target = ProtocolDeviceTarget()