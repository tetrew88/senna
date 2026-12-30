"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceMetadataEvents.protocolDeviceExtraDataUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolDeviceExtraDataUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolDeviceExtraDataUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolDeviceExtraDataUpdated
    target = ProtocolDeviceTarget()