"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientStateErrors.failedActivateServerClient import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedActivateServerClient_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedActivateServerClient

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedActivateServerClient
    target = ServerClientTarget()
