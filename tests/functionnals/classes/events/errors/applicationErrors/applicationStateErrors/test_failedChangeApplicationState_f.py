"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationStateErrors.failedChangeApplicationState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeApplicationState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeApplicationState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeApplicationState
    target = ApplicationTarget()
