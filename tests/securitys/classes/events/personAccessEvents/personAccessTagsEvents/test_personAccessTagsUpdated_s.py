"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessTagsEvents.personAccessTagsUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAccessTagsUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAccessTagsUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAccessTagsUpdated
    target = PersonAccessTarget()
