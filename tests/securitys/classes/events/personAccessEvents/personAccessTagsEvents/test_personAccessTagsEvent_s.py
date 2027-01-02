"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessTagsEvents.personAccessTagsEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAccessTagsEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAccessTagsEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAccessTagsEvent
    target = PersonAccessTarget()
