"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerLifeCycleErrors.failedInitializeNetworkServer import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInitializeNetworkServer_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInitializeNetworkServer

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInitializeNetworkServer
    target = NetworkServerTarget()
