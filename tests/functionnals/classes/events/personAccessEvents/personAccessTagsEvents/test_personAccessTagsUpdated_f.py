"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessTagsEvents.personAccessTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAccessTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAccessTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAccessTagsUpdated
    target = PersonAccessTarget()
