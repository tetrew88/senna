"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerLifeCycleErrors.failedInitializeNetworkServer import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInitializeNetworkServer_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInitializeNetworkServer

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInitializeNetworkServer
    target = NetworkServerTarget()
