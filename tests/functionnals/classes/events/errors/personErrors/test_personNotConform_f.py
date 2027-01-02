"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_personNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonNotConform
    target = PersonTarget()
