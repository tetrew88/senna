"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientStorageErrors.failedLoadServerClient import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLoadServerClient_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLoadServerClient

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLoadServerClient
    target = ServerClientTarget()
