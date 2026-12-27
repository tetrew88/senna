"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientStateErrors.serverClientLockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_serverClientLockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ServerClientLockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ServerClientLockedError
    target = ServerClientTarget()
