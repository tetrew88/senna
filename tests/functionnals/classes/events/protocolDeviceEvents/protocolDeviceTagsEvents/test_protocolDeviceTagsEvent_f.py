"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceTagsEvents.protocolDeviceTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolDeviceTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolDeviceTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolDeviceTagsEvent
    target = ProtocolDeviceTarget()