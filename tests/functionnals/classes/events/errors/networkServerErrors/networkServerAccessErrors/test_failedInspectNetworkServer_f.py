"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerAccessErrors.failedInspectNetworkServer import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInspectNetworkServer_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInspectNetworkServer

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInspectNetworkServer
    target = NetworkServerTarget()
