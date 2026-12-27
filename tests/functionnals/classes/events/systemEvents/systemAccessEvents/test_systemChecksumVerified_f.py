"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemAccessEvents.systemChecksumVerified import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemChecksumVerified_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemChecksumVerified

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemChecksumVerified
    target = SystemTarget()
