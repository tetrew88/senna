"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerOperationErrors.failedProcessNetworkServerMessage import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedProcessNetworkServerMessage_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedProcessNetworkServerMessage

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedProcessNetworkServerMessage
    target = NetworkServerTarget()
