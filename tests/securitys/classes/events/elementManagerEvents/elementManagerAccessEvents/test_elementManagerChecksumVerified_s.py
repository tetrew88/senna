"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerAccessEvents.elementManagerChecksumVerified import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementManagerChecksumVerified_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementManagerChecksumVerified

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementManagerChecksumVerified
    target = ElementManagerTarget()