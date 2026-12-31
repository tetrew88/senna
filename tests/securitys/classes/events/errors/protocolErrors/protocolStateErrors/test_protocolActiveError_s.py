"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolStateErrors.protocolActiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolActiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolActiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolActiveError
    target = ProtocolTarget()