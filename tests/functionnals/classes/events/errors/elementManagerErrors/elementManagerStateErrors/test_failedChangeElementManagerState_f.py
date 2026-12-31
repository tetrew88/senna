"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerStateErrors.failedChangeElementManagerState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeElementManagerState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeElementManagerState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeElementManagerState
    target = ElementManagerTarget()