"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeStateErrors.failedChangeChildModePriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeChildModePriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeChildModePriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeChildModePriority
    target = ChildModeTarget()
