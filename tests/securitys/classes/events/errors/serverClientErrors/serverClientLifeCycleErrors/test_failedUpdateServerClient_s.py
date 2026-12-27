"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientLifeCycleErrors.failedUpdateServerClient import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateServerClient_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateServerClient

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateServerClient
    target = ServerClientTarget()
