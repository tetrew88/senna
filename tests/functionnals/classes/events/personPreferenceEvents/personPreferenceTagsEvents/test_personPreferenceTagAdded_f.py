"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceTagsEvents.personPreferenceTagAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_personPreferenceTagAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonPreferenceTagAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonPreferenceTagAdded
    target = PersonPreferenceTarget()
