"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceTagsEvents.protocolDeviceTagRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolDeviceTagRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolDeviceTagRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolDeviceTagRemoved
    target = ProtocolDeviceTarget()