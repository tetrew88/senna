"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerStateErrors.failedChangeElementManagerState import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeElementManagerState_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeElementManagerState

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeElementManagerState
    target = ElementManagerTarget()