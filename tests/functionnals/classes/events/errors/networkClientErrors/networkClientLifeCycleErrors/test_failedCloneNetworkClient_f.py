"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientLifeCycleErrors.failedCloneNetworkClient import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCloneNetworkClient_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCloneNetworkClient

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCloneNetworkClient
    target = NetworkClientTarget()
