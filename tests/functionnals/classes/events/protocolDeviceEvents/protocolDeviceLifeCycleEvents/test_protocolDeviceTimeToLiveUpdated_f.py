"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceLifeCycleEvents.protocolDeviceTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolDeviceTimeToLiveUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolDeviceTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolDeviceTimeToLiveUpdated
    target = ProtocolDeviceTarget()