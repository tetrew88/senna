"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessTagsEvents.personAccessTagAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAccessTagAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAccessTagAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAccessTagAdded
    target = PersonAccessTarget()
