"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classStorageEvents.classUnregistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_classUnregistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ClassUnregistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ClassUnregistered
    target = MainClassTarget()
