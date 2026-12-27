"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientStateErrors.failedUnlockServerClient import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnlockServerClient_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnlockServerClient

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnlockServerClient
    target = ServerClientTarget()
