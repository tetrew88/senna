"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientStateErrors.failedLockServerClient import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLockServerClient_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLockServerClient

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLockServerClient
    target = ServerClientTarget()
