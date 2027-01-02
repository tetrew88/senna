"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personTagsEvents.personTagAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_personTagAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonTagAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonTagAdded
    target = PersonTarget()
