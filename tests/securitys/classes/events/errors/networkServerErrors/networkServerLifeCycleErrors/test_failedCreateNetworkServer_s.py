"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerLifeCycleErrors.failedCreateNetworkServer import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCreateNetworkServer_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCreateNetworkServer

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCreateNetworkServer
    target = NetworkServerTarget()
