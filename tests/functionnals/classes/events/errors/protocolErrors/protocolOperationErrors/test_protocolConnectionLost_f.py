"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolOperationErrors.protocolConnectionLost import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolConnectionLost_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolConnectionLost

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolConnectionLost
    target = ProtocolTarget()