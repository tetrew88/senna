"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_classEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ClassEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ClassEvent
    target = MainClassTarget()
