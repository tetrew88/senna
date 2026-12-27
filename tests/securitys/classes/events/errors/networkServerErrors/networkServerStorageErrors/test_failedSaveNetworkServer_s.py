"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerStorageErrors.failedSaveNetworkServer import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSaveNetworkServer_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSaveNetworkServer

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSaveNetworkServer
    target = NetworkServerTarget()
