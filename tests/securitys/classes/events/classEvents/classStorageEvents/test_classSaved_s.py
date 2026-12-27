"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classStorageEvents.classSaved import *
from tests.commons.commonTargetEventTests_s import *

class Test_classSaved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ClassSaved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ClassSaved
    target = MainClassTarget()
