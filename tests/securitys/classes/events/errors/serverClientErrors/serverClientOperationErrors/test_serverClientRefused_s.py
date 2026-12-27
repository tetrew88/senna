"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientOperationErrors.serverClientRefused import *
from tests.commons.commonTargetEventTests_s import *

class Test_serverClientRefused_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ServerClientRefused

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ServerClientRefused
    target = ServerClientTarget()
