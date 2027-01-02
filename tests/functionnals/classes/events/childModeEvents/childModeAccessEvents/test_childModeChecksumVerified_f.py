"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeAccessEvents.childModeChecksumVerified import *
from tests.commons.commonTargetEventTests_f import *

class Test_childModeChecksumVerified_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ChildModeChecksumVerified

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ChildModeChecksumVerified
    target = ChildModeTarget()
