"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerStorageErrors.failedRegisterNetworkServer import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRegisterNetworkServer_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRegisterNetworkServer

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRegisterNetworkServer
    target = NetworkServerTarget()
