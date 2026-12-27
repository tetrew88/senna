"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerOperationErrors.failedStopNetworkServer import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedStopNetworkServer_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedStopNetworkServer

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedStopNetworkServer
    target = NetworkServerTarget()
