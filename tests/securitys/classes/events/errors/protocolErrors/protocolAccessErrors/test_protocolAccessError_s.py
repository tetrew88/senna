"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolAccessErrors.protocolAccessError import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolAccessError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolAccessError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolAccessError
    target = ProtocolTarget()