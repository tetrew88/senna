"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientStateErrors.failedDisableServerClient import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDisableServerClient_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDisableServerClient

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDisableServerClient
    target = ServerClientTarget()
