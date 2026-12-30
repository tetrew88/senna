"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceStateEvents.protocolDeviceModificationDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolDeviceModificationDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolDeviceModificationDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolDeviceModificationDenied
    target = ProtocolDeviceTarget()