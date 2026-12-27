"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerOperationErrors.failedStartNetworkServer import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedStartNetworkServer_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedStartNetworkServer

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedStartNetworkServer
    target = NetworkServerTarget()
