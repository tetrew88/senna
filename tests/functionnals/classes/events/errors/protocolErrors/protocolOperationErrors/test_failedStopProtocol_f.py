"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolOperationErrors.failedStopProtocol import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedStopProtocol_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedStopProtocol

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedStopProtocol
    target = ProtocolTarget()