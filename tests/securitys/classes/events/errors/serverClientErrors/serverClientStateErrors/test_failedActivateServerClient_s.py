"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientStateErrors.failedActivateServerClient import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedActivateServerClient_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedActivateServerClient

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedActivateServerClient
    target = ServerClientTarget()
