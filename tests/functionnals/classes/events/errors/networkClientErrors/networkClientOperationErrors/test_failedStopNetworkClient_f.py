"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientOperationErrors.failedStopNetworkClient import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedStopNetworkClient_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedStopNetworkClient

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedStopNetworkClient
    target = NetworkClientTarget()
