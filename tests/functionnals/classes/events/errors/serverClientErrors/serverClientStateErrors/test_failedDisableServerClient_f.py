"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientStateErrors.failedDisableServerClient import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDisableServerClient_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDisableServerClient

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDisableServerClient
    target = ServerClientTarget()
