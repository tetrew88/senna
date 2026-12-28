"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modOperationEvents.modEnabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_modEnabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModEnabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModEnabled
    target = ModTarget()
