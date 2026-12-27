"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerStorageErrors.failedSaveNetworkServer import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSaveNetworkServer_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSaveNetworkServer

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSaveNetworkServer
    target = NetworkServerTarget()
