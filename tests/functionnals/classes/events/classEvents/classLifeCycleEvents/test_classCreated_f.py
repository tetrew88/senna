"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classLifeCycleEvents.classCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_classCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ClassCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ClassCreated
    target = MainClassTarget()
