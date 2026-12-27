"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerStateErrors.failedActivateNetworkServer import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedActivateNetworkServer_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedActivateNetworkServer

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedActivateNetworkServer
    target = NetworkServerTarget()
