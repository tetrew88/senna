"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientStateErrors.serverClientUnlockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_serverClientUnlockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ServerClientUnlockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ServerClientUnlockedError
    target = ServerClientTarget()
