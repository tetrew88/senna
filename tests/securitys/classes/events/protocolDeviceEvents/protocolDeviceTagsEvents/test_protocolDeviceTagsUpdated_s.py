"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceTagsEvents.protocolDeviceTagsUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolDeviceTagsUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolDeviceTagsUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolDeviceTagsUpdated
    target = ProtocolDeviceTarget()