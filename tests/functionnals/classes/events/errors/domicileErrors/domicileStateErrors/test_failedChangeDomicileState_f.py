"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileStateErrors.failedChangeDomicileState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeDomicileState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeDomicileState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeDomicileState
    target = DomicileTarget()