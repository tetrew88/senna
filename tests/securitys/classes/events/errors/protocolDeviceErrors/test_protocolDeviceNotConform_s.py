"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolDeviceNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolDeviceNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolDeviceNotConform
    target = ProtocolDeviceTarget()