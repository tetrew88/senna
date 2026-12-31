"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolStateErrors.failedDisableProtocol import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDisableProtocol_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDisableProtocol

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDisableProtocol
    target = ProtocolTarget()