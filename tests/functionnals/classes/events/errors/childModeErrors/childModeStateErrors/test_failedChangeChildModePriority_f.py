"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeStateErrors.failedChangeChildModePriority import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeChildModePriority_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeChildModePriority

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeChildModePriority
    target = ChildModeTarget()
