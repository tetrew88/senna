"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classStorageEvents.classUnregistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_classUnregistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ClassUnregistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ClassUnregistered
    target = MainClassTarget()
