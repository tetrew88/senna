"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientAccessErrors.failedInspectNetworkClient import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInspectNetworkClient_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInspectNetworkClient

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInspectNetworkClient
    target = NetworkClientTarget()
