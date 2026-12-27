"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStateErrors.failedChangeSystemComponentState import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeSystemComponentState_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeSystemComponentState

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeSystemComponentState
    target = SystemComponentTarget()
