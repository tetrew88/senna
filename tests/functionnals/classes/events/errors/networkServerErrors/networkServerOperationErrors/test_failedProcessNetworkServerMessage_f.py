"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerOperationErrors.failedProcessNetworkServerMessage import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedProcessNetworkServerMessage_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedProcessNetworkServerMessage

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedProcessNetworkServerMessage
    target = NetworkServerTarget()
