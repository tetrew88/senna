"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classStateEvents.classModificationDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_classModificationDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ClassModificationDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ClassModificationDenied
    target = MainClassTarget()
