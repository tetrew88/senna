"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolOperationErrors.protocolNotFound import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolNotFound_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolNotFound

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolNotFound
    target = ProtocolTarget()