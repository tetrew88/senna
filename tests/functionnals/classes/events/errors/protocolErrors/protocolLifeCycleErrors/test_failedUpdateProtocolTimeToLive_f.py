"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolLifeCycleErrors.failedUpdateProtocolTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateProtocolTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateProtocolTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateProtocolTimeToLive
    target = ProtocolTarget()