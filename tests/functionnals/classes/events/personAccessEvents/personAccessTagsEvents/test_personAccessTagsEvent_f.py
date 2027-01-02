"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessTagsEvents.personAccessTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAccessTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAccessTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAccessTagsEvent
    target = PersonAccessTarget()
