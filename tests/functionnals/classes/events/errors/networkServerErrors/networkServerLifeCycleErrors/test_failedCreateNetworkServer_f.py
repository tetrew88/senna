"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerLifeCycleErrors.failedCreateNetworkServer import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreateNetworkServer_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreateNetworkServer

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreateNetworkServer
    target = NetworkServerTarget()
