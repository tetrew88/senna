"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentStateEvents.systemComponentUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemComponentUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemComponentUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemComponentUnlocked
    target = SystemComponentTarget()
