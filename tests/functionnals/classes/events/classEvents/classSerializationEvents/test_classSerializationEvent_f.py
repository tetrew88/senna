"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classSerializationEvents.classSerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_classSerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ClassSerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ClassSerializationEvent
    target = MainClassTarget()
