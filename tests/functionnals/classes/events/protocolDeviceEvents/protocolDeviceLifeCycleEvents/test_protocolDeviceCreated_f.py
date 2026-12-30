"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceLifeCycleEvents.protocolDeviceCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolDeviceCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolDeviceCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolDeviceCreated
    target = ProtocolDeviceTarget()