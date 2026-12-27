"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classStateEvents.classStateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_classStateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ClassStateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ClassStateEvent
    target = MainClassTarget()
