"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientLifeCycleErrors.failedCreateServerClient import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreateServerClient_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreateServerClient

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreateServerClient
    target = ServerClientTarget()
