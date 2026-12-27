"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientStateErrors.serverClientInactiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_serverClientInactiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ServerClientInactiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ServerClientInactiveError
    target = ServerClientTarget()
