"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolOperationErrors.failedChangeProtocolInformation import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeProtocolInformation_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeProtocolInformation

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeProtocolInformation
    target = ProtocolTarget()