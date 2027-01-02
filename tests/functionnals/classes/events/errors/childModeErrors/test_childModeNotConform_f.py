"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_childModeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ChildModeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ChildModeNotConform
    target = ChildModeTarget()
