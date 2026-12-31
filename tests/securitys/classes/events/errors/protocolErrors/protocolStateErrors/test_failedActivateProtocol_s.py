"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolStateErrors.failedActivateProtocol import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedActivateProtocol_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedActivateProtocol

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedActivateProtocol
    target = ProtocolTarget()