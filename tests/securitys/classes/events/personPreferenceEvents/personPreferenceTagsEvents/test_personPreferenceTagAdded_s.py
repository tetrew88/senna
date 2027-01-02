"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceTagsEvents.personPreferenceTagAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_personPreferenceTagAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonPreferenceTagAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonPreferenceTagAdded
    target = PersonPreferenceTarget()
