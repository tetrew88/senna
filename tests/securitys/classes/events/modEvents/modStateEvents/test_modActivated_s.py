"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modStateEvents.modActivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_modActivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModActivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModActivated
    target = ModTarget()
