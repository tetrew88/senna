"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolStorageErrors.protocolStorageError import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolStorageError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolStorageError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolStorageError
    target = ProtocolTarget()