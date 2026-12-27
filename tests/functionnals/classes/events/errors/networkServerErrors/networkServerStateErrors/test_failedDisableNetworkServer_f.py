"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerStateErrors.failedDisableNetworkServer import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDisableNetworkServer_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDisableNetworkServer

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDisableNetworkServer
    target = NetworkServerTarget()
