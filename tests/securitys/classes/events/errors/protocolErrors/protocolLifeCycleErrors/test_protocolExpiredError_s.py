"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolLifeCycleErrors.protocolExpiredError import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolExpiredError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolExpiredError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolExpiredError
    target = ProtocolTarget()