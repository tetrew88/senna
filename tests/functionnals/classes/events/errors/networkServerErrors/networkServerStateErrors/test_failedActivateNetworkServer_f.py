"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerStateErrors.failedActivateNetworkServer import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedActivateNetworkServer_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedActivateNetworkServer

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedActivateNetworkServer
    target = NetworkServerTarget()
