"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientAccessErrors.failedInspectNetworkClient import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInspectNetworkClient_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInspectNetworkClient

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInspectNetworkClient
    target = NetworkClientTarget()
