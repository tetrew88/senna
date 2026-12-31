"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolStorageErrors.protocolStorageError import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolStorageError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolStorageError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolStorageError
    target = ProtocolTarget()