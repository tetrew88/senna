"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classAccessEvents.classAccessEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_classAccessEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ClassAccessEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ClassAccessEvent
    target = MainClassTarget()
