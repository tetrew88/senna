"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceLifeCycleErrors.protocolDeviceLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolDeviceLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolDeviceLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolDeviceLifeCycleError
    target = ProtocolDeviceTarget()