"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerAccessEvents.elementManagerChecksumVerified import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementManagerChecksumVerified_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementManagerChecksumVerified

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementManagerChecksumVerified
    target = ElementManagerTarget()