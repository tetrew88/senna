"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceStateErrors.failedCheckPersonPreferenceConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckPersonPreferenceConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckPersonPreferenceConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckPersonPreferenceConformity
    target = PersonPreferenceTarget()
