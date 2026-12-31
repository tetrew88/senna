"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolAttributeNotConform
    target = ProtocolTarget()