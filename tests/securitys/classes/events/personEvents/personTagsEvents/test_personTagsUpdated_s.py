"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personTagsEvents.personTagsUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_personTagsUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonTagsUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonTagsUpdated
    target = PersonTarget()
