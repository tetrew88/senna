"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerOperationErrors.failedStopNetworkServer import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedStopNetworkServer_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedStopNetworkServer

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedStopNetworkServer
    target = NetworkServerTarget()
