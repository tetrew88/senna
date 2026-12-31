"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolOperationErrors.failedSendProtocolValue import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSendProtocolValue_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSendProtocolValue

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSendProtocolValue
    target = ProtocolTarget()