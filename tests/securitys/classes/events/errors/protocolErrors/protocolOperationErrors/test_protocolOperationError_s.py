"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolOperationErrors.protocolOperationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolOperationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolOperationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolOperationError
    target = ProtocolTarget()