"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientLifeCycleErrors.failedCloneServerClient import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCloneServerClient_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCloneServerClient

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCloneServerClient
    target = ServerClientTarget()
