"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceMetadataEvents.protocolDeviceSourceNameUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolDeviceSourceNameUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolDeviceSourceNameUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolDeviceSourceNameUpdated
    target = ProtocolDeviceTarget()