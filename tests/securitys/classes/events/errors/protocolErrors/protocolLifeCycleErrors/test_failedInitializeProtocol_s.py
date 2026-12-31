"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolLifeCycleErrors.failedInitializeProtocol import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInitializeProtocol_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInitializeProtocol

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInitializeProtocol
    target = ProtocolTarget()