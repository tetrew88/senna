"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modOperationEvents.modAuthorizationRevoked import *
from tests.commons.commonTargetEventTests_f import *

class Test_modAuthorizationRevoked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModAuthorizationRevoked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModAuthorizationRevoked
    target = ModTarget()
