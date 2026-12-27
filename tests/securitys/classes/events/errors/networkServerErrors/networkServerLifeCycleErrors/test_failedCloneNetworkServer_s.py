"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerLifeCycleErrors.failedCloneNetworkServer import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCloneNetworkServer_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCloneNetworkServer

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCloneNetworkServer
    target = NetworkServerTarget()
