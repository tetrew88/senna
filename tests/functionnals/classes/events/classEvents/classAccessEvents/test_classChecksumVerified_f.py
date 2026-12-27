"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classAccessEvents.classChecksumVerified import *
from tests.commons.commonTargetEventTests_f import *

class Test_classChecksumVerified_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ClassChecksumVerified

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ClassChecksumVerified
    target = MainClassTarget()
