"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientLifeCycleErrors.failedCreateServerClient import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCreateServerClient_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCreateServerClient

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCreateServerClient
    target = ServerClientTarget()
