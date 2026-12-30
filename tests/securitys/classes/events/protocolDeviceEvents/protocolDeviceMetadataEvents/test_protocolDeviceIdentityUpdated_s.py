"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceMetadataEvents.protocolDeviceIdentityUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolDeviceIdentityUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolDeviceIdentityUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolDeviceIdentityUpdated
    target = ProtocolDeviceTarget()