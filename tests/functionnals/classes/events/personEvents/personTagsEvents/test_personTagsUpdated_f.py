"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personTagsEvents.personTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_personTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonTagsUpdated
    target = PersonTarget()
