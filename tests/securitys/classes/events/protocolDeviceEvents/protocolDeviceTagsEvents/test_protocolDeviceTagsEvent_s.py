"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceTagsEvents.protocolDeviceTagsEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolDeviceTagsEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolDeviceTagsEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolDeviceTagsEvent
    target = ProtocolDeviceTarget()