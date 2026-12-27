"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientAccessErrors.serverClientAccessDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_serverClientAccessDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ServerClientAccessDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ServerClientAccessDenied
    target = ServerClientTarget()
