"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classStorageEvents.classRegistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_classRegistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ClassRegistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ClassRegistered
    target = MainClassTarget()
