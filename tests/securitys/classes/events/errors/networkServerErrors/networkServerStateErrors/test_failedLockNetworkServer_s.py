"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerStateErrors.failedLockNetworkServer import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLockNetworkServer_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLockNetworkServer

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLockNetworkServer
    target = NetworkServerTarget()
