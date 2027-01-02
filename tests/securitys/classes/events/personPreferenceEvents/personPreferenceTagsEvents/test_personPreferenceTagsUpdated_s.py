"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceTagsEvents.personPreferenceTagsUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_personPreferenceTagsUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonPreferenceTagsUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonPreferenceTagsUpdated
    target = PersonPreferenceTarget()
