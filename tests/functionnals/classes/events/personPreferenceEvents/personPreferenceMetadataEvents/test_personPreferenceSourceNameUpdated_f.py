"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceMetadataEvents.personPreferenceSourceNameUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_personPreferenceSourceNameUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonPreferenceSourceNameUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonPreferenceSourceNameUpdated
    target = PersonPreferenceTarget()
