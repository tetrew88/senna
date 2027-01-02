"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceTagsEvents.personPreferenceTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_personPreferenceTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonPreferenceTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonPreferenceTagsUpdated
    target = PersonPreferenceTarget()
