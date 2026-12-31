"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolOperationErrors.protocolConnectionLost import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolConnectionLost_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolConnectionLost

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolConnectionLost
    target = ProtocolTarget()