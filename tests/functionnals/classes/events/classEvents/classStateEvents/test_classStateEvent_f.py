"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classStateEvents.classStateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_classStateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ClassStateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ClassStateEvent
    target = MainClassTarget()
