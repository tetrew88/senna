"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceOperationEvents.protocolDeviceInformationChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolDeviceInformationChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolDeviceInformationChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolDeviceInformationChanged
    target = ProtocolDeviceTarget()