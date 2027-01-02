"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceStateEvents.personPreferenceModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_personPreferenceModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonPreferenceModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonPreferenceModificationDenied
    target = PersonPreferenceTarget()
