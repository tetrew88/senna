"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classStorageEvents.classSaved import *
from tests.commons.commonTargetEventTests_f import *

class Test_classSaved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ClassSaved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ClassSaved
    target = MainClassTarget()
