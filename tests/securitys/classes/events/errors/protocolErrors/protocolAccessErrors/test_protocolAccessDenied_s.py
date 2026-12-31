"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolAccessErrors.protocolAccessDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolAccessDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolAccessDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolAccessDenied
    target = ProtocolTarget()