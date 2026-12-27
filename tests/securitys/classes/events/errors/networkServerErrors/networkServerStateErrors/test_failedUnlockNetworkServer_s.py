"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerStateErrors.failedUnlockNetworkServer import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnlockNetworkServer_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnlockNetworkServer

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnlockNetworkServer
    target = NetworkServerTarget()
