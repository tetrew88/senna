"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceTagsEvents.personPreferenceTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_personPreferenceTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonPreferenceTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonPreferenceTagsEvent
    target = PersonPreferenceTarget()
