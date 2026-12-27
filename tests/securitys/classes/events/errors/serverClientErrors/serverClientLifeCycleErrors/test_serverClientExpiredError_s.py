"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientLifeCycleErrors.serverClientExpiredError import *
from tests.commons.commonTargetEventTests_s import *

class Test_serverClientExpiredError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ServerClientExpiredError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ServerClientExpiredError
    target = ServerClientTarget()
