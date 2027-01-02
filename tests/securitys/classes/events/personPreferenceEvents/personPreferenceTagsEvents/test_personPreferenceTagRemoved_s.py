"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceTagsEvents.personPreferenceTagRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_personPreferenceTagRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonPreferenceTagRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonPreferenceTagRemoved
    target = PersonPreferenceTarget()
