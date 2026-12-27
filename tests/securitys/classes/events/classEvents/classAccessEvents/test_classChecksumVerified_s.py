"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classAccessEvents.classChecksumVerified import *
from tests.commons.commonTargetEventTests_s import *

class Test_classChecksumVerified_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ClassChecksumVerified

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ClassChecksumVerified
    target = MainClassTarget()
