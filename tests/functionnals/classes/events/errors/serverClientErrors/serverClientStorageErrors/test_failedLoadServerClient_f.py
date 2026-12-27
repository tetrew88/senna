"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientStorageErrors.failedLoadServerClient import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLoadServerClient_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLoadServerClient

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLoadServerClient
    target = ServerClientTarget()
