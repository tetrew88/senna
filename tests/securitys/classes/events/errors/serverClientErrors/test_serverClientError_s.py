"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientError import *
from tests.commons.commonTargetEventTests_s import *

class Test_serverClientError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ServerClientError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ServerClientError
    target = ServerClientTarget()
