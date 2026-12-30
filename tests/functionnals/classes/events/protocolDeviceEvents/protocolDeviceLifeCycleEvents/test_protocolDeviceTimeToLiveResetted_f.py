"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceLifeCycleEvents.protocolDeviceTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolDeviceTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolDeviceTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolDeviceTimeToLiveResetted
    target = ProtocolDeviceTarget()