"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileOperationErrors.failedChangeDomicileStatus import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeDomicileStatus_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeDomicileStatus

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeDomicileStatus
    target = DomicileTarget()