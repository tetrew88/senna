"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modOperationEvents.modAuthorizationRevoked import *
from tests.commons.commonTargetEventTests_s import *

class Test_modAuthorizationRevoked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModAuthorizationRevoked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModAuthorizationRevoked
    target = ModTarget()
