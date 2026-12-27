"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientLifeCycleErrors.serverClientExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_serverClientExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ServerClientExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ServerClientExpiredError
    target = ServerClientTarget()
