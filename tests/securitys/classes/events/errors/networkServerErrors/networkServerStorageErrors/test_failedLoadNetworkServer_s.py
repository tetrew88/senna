"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerStorageErrors.failedLoadNetworkServer import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLoadNetworkServer_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLoadNetworkServer

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLoadNetworkServer
    target = NetworkServerTarget()
