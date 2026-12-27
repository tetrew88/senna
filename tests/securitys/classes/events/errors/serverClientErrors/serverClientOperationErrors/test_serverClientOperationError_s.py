"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientOperationErrors.serverClientOperationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_serverClientOperationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ServerClientOperationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ServerClientOperationError
    target = ServerClientTarget()
