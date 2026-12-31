"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolLifeCycleErrors.failedCreateProtocol import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCreateProtocol_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCreateProtocol

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCreateProtocol
    target = ProtocolTarget()