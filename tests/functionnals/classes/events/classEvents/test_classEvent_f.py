"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_classEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ClassEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ClassEvent
    target = MainClassTarget()
