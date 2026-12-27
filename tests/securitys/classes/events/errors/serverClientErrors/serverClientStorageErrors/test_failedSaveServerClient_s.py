"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientStorageErrors.failedSaveServerClient import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSaveServerClient_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSaveServerClient

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSaveServerClient
    target = ServerClientTarget()
