"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classStateEvents.classActivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_classActivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ClassActivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ClassActivated
    target = MainClassTarget()
