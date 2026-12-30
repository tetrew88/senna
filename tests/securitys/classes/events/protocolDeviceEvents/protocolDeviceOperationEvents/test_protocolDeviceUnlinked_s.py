"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceOperationEvents.protocolDeviceUnlinked import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolDeviceUnlinked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolDeviceUnlinked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolDeviceUnlinked
    target = ProtocolDeviceTarget()