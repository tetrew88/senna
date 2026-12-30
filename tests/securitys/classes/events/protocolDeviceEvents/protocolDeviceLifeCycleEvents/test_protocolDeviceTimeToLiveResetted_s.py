"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceLifeCycleEvents.protocolDeviceTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolDeviceTimeToLiveResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolDeviceTimeToLiveResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolDeviceTimeToLiveResetted
    target = ProtocolDeviceTarget()