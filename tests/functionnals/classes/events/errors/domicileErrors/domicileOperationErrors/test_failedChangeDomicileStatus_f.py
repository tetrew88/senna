"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileOperationErrors.failedChangeDomicileStatus import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeDomicileStatus_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeDomicileStatus

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeDomicileStatus
    target = DomicileTarget()