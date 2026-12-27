"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientOperationErrors.failedProcessNetworkClientMessage import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedProcessNetworkClientMessage_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedProcessNetworkClientMessage

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedProcessNetworkClientMessage
    target = NetworkClientTarget()
