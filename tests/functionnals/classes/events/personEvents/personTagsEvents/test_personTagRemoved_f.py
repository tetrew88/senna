"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personTagsEvents.personTagRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_personTagRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonTagRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonTagRemoved
    target = PersonTarget()
