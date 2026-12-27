"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientStorageErrors.failedRegisterServerClient import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRegisterServerClient_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRegisterServerClient

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRegisterServerClient
    target = ServerClientTarget()
