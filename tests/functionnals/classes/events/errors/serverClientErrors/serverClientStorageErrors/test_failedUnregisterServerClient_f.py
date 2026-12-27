"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientStorageErrors.failedUnregisterServerClient import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnregisterServerClient_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnregisterServerClient

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnregisterServerClient
    target = ServerClientTarget()
