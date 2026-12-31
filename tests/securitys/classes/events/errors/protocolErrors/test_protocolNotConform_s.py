"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolNotConform
    target = ProtocolTarget()