"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classLifeCycleEvents.classUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_classUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ClassUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ClassUpdated
    target = MainClassTarget()
