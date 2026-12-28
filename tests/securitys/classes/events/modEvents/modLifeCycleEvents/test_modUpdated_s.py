"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modLifeCycleEvents.modUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_modUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModUpdated
    target = ModTarget()
