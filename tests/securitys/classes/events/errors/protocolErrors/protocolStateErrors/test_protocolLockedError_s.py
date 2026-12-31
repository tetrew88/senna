"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolStateErrors.protocolLockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolLockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolLockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolLockedError
    target = ProtocolTarget()