"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessTagsEvents.personAccessTagRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAccessTagRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAccessTagRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAccessTagRemoved
    target = PersonAccessTarget()
