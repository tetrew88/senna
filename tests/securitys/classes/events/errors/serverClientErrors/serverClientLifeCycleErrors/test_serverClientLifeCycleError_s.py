"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientLifeCycleErrors.serverClientLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_serverClientLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ServerClientLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ServerClientLifeCycleError
    target = ServerClientTarget()
