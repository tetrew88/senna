"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personTagsEvents.personTagRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_personTagRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonTagRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonTagRemoved
    target = PersonTarget()
