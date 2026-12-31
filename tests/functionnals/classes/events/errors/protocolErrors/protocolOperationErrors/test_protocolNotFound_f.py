"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolOperationErrors.protocolNotFound import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolNotFound_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolNotFound

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolNotFound
    target = ProtocolTarget()