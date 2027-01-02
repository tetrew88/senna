"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessTagsEvents.personAccessTagRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAccessTagRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAccessTagRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAccessTagRemoved
    target = PersonAccessTarget()
