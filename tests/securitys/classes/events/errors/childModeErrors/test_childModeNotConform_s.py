"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_childModeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ChildModeNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ChildModeNotConform
    target = ChildModeTarget()
