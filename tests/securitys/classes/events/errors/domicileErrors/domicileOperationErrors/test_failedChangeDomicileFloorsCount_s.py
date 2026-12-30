"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileOperationErrors.failedChangeDomicileFloorsCount import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeDomicileFloorsCount_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeDomicileFloorsCount

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeDomicileFloorsCount
    target = DomicileTarget()