"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personTagsEvents.personTagAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_personTagAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonTagAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonTagAdded
    target = PersonTarget()
