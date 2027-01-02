"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personTagsEvents.personTagsEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_personTagsEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonTagsEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonTagsEvent
    target = PersonTarget()
