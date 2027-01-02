"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeStateErrors.failedCheckChildModeConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckChildModeConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckChildModeConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckChildModeConformity
    target = ChildModeTarget()
