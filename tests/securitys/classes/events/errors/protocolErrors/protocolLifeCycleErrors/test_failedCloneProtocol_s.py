"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolLifeCycleErrors.failedCloneProtocol import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCloneProtocol_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCloneProtocol

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCloneProtocol
    target = ProtocolTarget()