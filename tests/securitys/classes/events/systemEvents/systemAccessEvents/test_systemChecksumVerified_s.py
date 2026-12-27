"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemAccessEvents.systemChecksumVerified import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemChecksumVerified_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemChecksumVerified

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemChecksumVerified
    target = SystemTarget()
