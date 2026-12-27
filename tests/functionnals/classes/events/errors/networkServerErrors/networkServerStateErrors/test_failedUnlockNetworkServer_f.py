"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerStateErrors.failedUnlockNetworkServer import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnlockNetworkServer_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnlockNetworkServer

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnlockNetworkServer
    target = NetworkServerTarget()
