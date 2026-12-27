"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classAccessEvents.classAccessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_classAccessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ClassAccessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ClassAccessEvent
    target = MainClassTarget()
