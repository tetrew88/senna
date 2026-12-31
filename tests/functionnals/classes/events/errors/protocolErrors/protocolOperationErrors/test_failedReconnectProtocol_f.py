"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolOperationErrors.failedReconnectProtocol import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedReconnectProtocol_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedReconnectProtocol

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedReconnectProtocol
    target = ProtocolTarget()