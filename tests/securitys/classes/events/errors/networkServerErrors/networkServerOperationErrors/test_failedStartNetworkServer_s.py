"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerOperationErrors.failedStartNetworkServer import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedStartNetworkServer_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedStartNetworkServer

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedStartNetworkServer
    target = NetworkServerTarget()
