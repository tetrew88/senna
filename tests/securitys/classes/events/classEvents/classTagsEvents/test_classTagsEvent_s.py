"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classTagsEvents.classTagsEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_classTagsEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ClassTagsEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ClassTagsEvent
    target = MainClassTarget()
