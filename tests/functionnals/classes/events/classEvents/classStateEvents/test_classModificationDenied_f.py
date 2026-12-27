"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classStateEvents.classModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_classModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ClassModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ClassModificationDenied
    target = MainClassTarget()
