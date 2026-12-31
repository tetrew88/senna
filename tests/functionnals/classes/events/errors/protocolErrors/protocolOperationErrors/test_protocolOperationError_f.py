"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolOperationErrors.protocolOperationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolOperationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolOperationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolOperationError
    target = ProtocolTarget()