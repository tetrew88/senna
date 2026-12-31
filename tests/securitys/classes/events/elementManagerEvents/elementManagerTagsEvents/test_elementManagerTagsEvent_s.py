"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerTagsEvents.elementManagerTagsEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementManagerTagsEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementManagerTagsEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementManagerTagsEvent
    target = ElementManagerTarget()