"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modOperationEvents.modDisabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_modDisabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModDisabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModDisabled
    target = ModTarget()
