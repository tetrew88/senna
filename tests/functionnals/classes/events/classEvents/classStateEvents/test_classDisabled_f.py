"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classStateEvents.classDisabled import *
from tests.commons.commonTargetEventTests_f import *

class Test_classDisabled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ClassDisabled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ClassDisabled
    target = MainClassTarget()
