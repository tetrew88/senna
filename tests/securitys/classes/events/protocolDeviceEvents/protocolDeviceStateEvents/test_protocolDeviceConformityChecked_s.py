"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceStateEvents.protocolDeviceConformityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolDeviceConformityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolDeviceConformityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolDeviceConformityChecked
    target = ProtocolDeviceTarget()