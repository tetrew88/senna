"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerStorageErrors.failedRegisterNetworkServer import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRegisterNetworkServer_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRegisterNetworkServer

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRegisterNetworkServer
    target = NetworkServerTarget()
