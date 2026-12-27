"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientAccessErrors.serverClientAccessError import *
from tests.commons.commonTargetEventTests_s import *

class Test_serverClientAccessError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ServerClientAccessError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ServerClientAccessError
    target = ServerClientTarget()
