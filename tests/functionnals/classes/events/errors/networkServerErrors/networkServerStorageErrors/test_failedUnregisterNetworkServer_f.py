"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerStorageErrors.failedUnregisterNetworkServer import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnregisterNetworkServer_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnregisterNetworkServer

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnregisterNetworkServer
    target = NetworkServerTarget()
