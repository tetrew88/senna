"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentStateEvents.systemComponentLocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemComponentLocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemComponentLocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemComponentLocked
    target = SystemComponentTarget()
