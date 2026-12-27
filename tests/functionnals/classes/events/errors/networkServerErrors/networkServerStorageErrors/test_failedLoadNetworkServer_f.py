"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerStorageErrors.failedLoadNetworkServer import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLoadNetworkServer_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLoadNetworkServer

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLoadNetworkServer
    target = NetworkServerTarget()
