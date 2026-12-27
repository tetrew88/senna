"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classStateEvents.classDisabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_classDisabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ClassDisabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ClassDisabled
    target = MainClassTarget()
