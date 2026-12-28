"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationStateErrors.failedChangeApplicationState import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeApplicationState_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeApplicationState

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeApplicationState
    target = ApplicationTarget()
