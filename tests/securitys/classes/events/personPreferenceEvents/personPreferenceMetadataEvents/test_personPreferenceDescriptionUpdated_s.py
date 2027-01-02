"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceMetadataEvents.personPreferenceDescriptionUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_personPreferenceDescriptionUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonPreferenceDescriptionUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonPreferenceDescriptionUpdated
    target = PersonPreferenceTarget()
