"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolDeviceAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolDeviceAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolDeviceAttributeNotConform
    target = ProtocolDeviceTarget()