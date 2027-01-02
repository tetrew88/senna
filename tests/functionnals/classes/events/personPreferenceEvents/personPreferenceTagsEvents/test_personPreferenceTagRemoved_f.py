"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceTagsEvents.personPreferenceTagRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_personPreferenceTagRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonPreferenceTagRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonPreferenceTagRemoved
    target = PersonPreferenceTarget()
