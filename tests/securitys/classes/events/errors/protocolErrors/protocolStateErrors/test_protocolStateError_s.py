"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolStateErrors.protocolStateError import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolStateError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolStateError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolStateError
    target = ProtocolTarget()