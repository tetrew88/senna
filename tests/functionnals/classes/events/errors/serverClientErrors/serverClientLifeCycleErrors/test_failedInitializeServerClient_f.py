"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientLifeCycleErrors.failedInitializeServerClient import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInitializeServerClient_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInitializeServerClient

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInitializeServerClient
    target = ServerClientTarget()
