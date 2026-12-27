"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerStateErrors.failedLockNetworkServer import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLockNetworkServer_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLockNetworkServer

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLockNetworkServer
    target = NetworkServerTarget()
