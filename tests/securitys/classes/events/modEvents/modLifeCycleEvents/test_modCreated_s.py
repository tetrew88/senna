"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modLifeCycleEvents.modCreated import *
from tests.commons.commonTargetEventTests_s import *

class Test_modCreated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModCreated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModCreated
    target = ModTarget()
