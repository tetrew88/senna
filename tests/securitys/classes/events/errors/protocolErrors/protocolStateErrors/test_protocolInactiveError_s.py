"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolStateErrors.protocolInactiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolInactiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolInactiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolInactiveError
    target = ProtocolTarget()