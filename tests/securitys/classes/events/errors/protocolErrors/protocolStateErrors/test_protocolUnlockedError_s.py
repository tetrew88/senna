"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolStateErrors.protocolUnlockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolUnlockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolUnlockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolUnlockedError
    target = ProtocolTarget()