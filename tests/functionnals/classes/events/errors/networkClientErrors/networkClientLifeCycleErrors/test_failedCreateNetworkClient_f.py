"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientLifeCycleErrors.failedCreateNetworkClient import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreateNetworkClient_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreateNetworkClient

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreateNetworkClient
    target = NetworkClientTarget()
