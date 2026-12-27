"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classStorageEvents.classLoaded import *
from tests.commons.commonTargetEventTests_f import *

class Test_classLoaded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ClassLoaded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ClassLoaded
    target = MainClassTarget()
