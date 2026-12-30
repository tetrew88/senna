"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceLifeCycleErrors.protocolDeviceLifeCycleError import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolDeviceLifeCycleError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolDeviceLifeCycleError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolDeviceLifeCycleError
    target = ProtocolDeviceTarget()