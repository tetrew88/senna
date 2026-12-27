"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerAccessErrors.failedInspectNetworkServer import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInspectNetworkServer_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInspectNetworkServer

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInspectNetworkServer
    target = NetworkServerTarget()
