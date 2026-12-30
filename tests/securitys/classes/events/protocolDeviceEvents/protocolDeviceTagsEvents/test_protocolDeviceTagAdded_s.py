"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceTagsEvents.protocolDeviceTagAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolDeviceTagAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolDeviceTagAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolDeviceTagAdded
    target = ProtocolDeviceTarget()