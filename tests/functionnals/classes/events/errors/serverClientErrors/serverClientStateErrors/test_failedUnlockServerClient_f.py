"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientStateErrors.failedUnlockServerClient import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnlockServerClient_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnlockServerClient

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnlockServerClient
    target = ServerClientTarget()
