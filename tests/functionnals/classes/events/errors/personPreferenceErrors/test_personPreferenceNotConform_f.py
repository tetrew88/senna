"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_personPreferenceNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonPreferenceNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonPreferenceNotConform
    target = PersonPreferenceTarget()
