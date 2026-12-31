"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerTagsEvents.elementManagerTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementManagerTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementManagerTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementManagerTagsEvent
    target = ElementManagerTarget()