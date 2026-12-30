"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolDeviceNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolDeviceNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolDeviceNotConform
    target = ProtocolDeviceTarget()