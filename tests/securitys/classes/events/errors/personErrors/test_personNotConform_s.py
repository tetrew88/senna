"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_personNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonNotConform
    target = PersonTarget()
