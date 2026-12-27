"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientLifeCycleErrors.failedInitializeServerClient import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInitializeServerClient_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInitializeServerClient

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInitializeServerClient
    target = ServerClientTarget()
