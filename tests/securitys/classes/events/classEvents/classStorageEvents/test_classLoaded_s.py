"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classStorageEvents.classLoaded import *
from tests.commons.commonTargetEventTests_s import *

class Test_classLoaded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ClassLoaded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ClassLoaded
    target = MainClassTarget()
