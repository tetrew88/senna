"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientStateErrors.failedLockServerClient import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLockServerClient_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLockServerClient

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLockServerClient
    target = ServerClientTarget()
