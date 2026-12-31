"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolAttributeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolAttributeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolAttributeNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolAttributeNotConform
    target = ProtocolTarget()