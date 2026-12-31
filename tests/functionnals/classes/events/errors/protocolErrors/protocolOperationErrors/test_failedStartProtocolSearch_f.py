"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolOperationErrors.failedStartProtocolSearch import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedStartProtocolSearch_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedStartProtocolSearch

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedStartProtocolSearch
    target = ProtocolTarget()