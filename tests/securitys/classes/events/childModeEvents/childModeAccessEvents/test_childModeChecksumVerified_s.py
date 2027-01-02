"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeAccessEvents.childModeChecksumVerified import *
from tests.commons.commonTargetEventTests_s import *

class Test_childModeChecksumVerified_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ChildModeChecksumVerified

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ChildModeChecksumVerified
    target = ChildModeTarget()
