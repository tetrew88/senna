"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceAttributeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolDeviceAttributeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolDeviceAttributeNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolDeviceAttributeNotConform
    target = ProtocolDeviceTarget()