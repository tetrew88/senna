"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolOperationErrors.failedStopProtocolSearch import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedStopProtocolSearch_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedStopProtocolSearch

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedStopProtocolSearch
    target = ProtocolTarget()