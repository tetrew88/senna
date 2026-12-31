"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolOperationErrors.failedChangeProtocolInformation import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeProtocolInformation_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeProtocolInformation

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeProtocolInformation
    target = ProtocolTarget()