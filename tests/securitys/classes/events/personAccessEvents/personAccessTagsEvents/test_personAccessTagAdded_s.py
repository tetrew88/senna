"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessTagsEvents.personAccessTagAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAccessTagAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAccessTagAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAccessTagAdded
    target = PersonAccessTarget()
