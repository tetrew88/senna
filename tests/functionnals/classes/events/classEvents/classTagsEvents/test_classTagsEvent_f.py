"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classTagsEvents.classTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_classTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ClassTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ClassTagsEvent
    target = MainClassTarget()
