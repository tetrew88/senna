"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientStorageErrors.failedRegisterServerClient import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRegisterServerClient_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRegisterServerClient

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRegisterServerClient
    target = ServerClientTarget()
