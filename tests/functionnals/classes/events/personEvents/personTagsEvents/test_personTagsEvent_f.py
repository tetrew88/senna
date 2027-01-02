"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personTagsEvents.personTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_personTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonTagsEvent
    target = PersonTarget()
