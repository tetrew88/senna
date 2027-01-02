"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceMetadataEvents.personPreferenceIdentityUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_personPreferenceIdentityUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonPreferenceIdentityUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonPreferenceIdentityUpdated
    target = PersonPreferenceTarget()
