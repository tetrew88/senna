"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classLifeCycleEvents.classUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_classUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ClassUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ClassUpdated
    target = MainClassTarget()
