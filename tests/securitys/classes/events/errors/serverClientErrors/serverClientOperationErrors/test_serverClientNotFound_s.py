"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientOperationErrors.serverClientNotFound import *
from tests.commons.commonTargetEventTests_s import *

class Test_serverClientNotFound_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ServerClientNotFound

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ServerClientNotFound
    target = ServerClientTarget()
