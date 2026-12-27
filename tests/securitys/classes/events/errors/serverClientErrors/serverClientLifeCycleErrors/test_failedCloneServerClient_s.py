"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientLifeCycleErrors.failedCloneServerClient import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCloneServerClient_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCloneServerClient

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCloneServerClient
    target = ServerClientTarget()
