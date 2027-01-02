"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceMetadataEvents.personPreferenceDescriptionUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_personPreferenceDescriptionUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonPreferenceDescriptionUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonPreferenceDescriptionUpdated
    target = PersonPreferenceTarget()
