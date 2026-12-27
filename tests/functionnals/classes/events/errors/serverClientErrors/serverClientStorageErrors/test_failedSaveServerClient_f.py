"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientStorageErrors.failedSaveServerClient import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSaveServerClient_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSaveServerClient

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSaveServerClient
    target = ServerClientTarget()
