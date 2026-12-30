"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceMetadataEvents.protocolDeviceDescriptionUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolDeviceDescriptionUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolDeviceDescriptionUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolDeviceDescriptionUpdated
    target = ProtocolDeviceTarget()