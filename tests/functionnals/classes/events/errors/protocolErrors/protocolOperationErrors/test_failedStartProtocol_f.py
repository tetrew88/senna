"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolOperationErrors.failedStartProtocol import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedStartProtocol_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedStartProtocol

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedStartProtocol
    target = ProtocolTarget()