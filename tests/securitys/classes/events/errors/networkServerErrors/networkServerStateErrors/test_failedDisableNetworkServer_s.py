"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerStateErrors.failedDisableNetworkServer import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDisableNetworkServer_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDisableNetworkServer

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDisableNetworkServer
    target = NetworkServerTarget()
