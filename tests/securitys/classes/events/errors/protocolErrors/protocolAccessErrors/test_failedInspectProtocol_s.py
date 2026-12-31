"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolAccessErrors.failedInspectProtocol import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInspectProtocol_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInspectProtocol

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInspectProtocol
    target = ProtocolTarget()