"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modOperationEvents.modAuthorized import *
from tests.commons.commonTargetEventTests_s import *

class Test_modAuthorized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModAuthorized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModAuthorized
    target = ModTarget()
