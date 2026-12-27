"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerOperationErrors.failedAcceptNetworkServerClient import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAcceptNetworkServerClient_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAcceptNetworkServerClient

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAcceptNetworkServerClient
    target = NetworkServerTarget()
