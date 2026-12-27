"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerLifeCycleErrors.failedCloneNetworkServer import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCloneNetworkServer_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCloneNetworkServer

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCloneNetworkServer
    target = NetworkServerTarget()
