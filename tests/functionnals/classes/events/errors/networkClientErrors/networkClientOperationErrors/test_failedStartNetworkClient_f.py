"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientOperationErrors.failedStartNetworkClient import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedStartNetworkClient_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedStartNetworkClient

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedStartNetworkClient
    target = NetworkClientTarget()
