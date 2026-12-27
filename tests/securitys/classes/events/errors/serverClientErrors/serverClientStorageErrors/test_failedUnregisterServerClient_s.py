"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientStorageErrors.failedUnregisterServerClient import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnregisterServerClient_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnregisterServerClient

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnregisterServerClient
    target = ServerClientTarget()
