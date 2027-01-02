"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceMetadataEvents.personPreferenceSourceNameUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_personPreferenceSourceNameUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonPreferenceSourceNameUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonPreferenceSourceNameUpdated
    target = PersonPreferenceTarget()
