"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileStateErrors.failedChangeDomicileState import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeDomicileState_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeDomicileState

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeDomicileState
    target = DomicileTarget()