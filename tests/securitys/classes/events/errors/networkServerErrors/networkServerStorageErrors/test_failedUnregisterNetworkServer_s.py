"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerStorageErrors.failedUnregisterNetworkServer import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnregisterNetworkServer_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnregisterNetworkServer

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnregisterNetworkServer
    target = NetworkServerTarget()
