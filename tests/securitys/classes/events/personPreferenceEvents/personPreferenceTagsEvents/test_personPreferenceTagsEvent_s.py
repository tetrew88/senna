"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceTagsEvents.personPreferenceTagsEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_personPreferenceTagsEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonPreferenceTagsEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonPreferenceTagsEvent
    target = PersonPreferenceTarget()
