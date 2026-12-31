"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolStateErrors.failedChangeProtocolState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeProtocolState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeProtocolState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeProtocolState
    target = ProtocolTarget()