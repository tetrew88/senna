"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerLifeCycleErrors.failedUpdateNetworkServer import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateNetworkServer_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateNetworkServer

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateNetworkServer
    target = NetworkServerTarget()
