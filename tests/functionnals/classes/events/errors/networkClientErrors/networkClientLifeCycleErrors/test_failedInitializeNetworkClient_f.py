"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientLifeCycleErrors.failedInitializeNetworkClient import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInitializeNetworkClient_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInitializeNetworkClient

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInitializeNetworkClient
    target = NetworkClientTarget()
