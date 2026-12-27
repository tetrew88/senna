"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classLifeCycleEvents.classCreated import *
from tests.commons.commonTargetEventTests_s import *

class Test_classCreated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ClassCreated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ClassCreated
    target = MainClassTarget()
