"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStateErrors.failedChangeSystemComponentState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeSystemComponentState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeSystemComponentState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeSystemComponentState
    target = SystemComponentTarget()
