"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classStateEvents.classActivated import *
from tests.commons.commonTargetEventTests_f import *

class Test_classActivated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ClassActivated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ClassActivated
    target = MainClassTarget()
