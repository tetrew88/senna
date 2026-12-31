"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolError import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolError
    target = ProtocolTarget()