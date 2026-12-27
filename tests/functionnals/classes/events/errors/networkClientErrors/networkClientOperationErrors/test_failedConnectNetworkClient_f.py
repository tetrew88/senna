"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientOperationErrors.failedConnectNetworkClient import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedConnectNetworkClient_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedConnectNetworkClient

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedConnectNetworkClient
    target = NetworkClientTarget()
