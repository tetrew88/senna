"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileOperationErrors.failedChangeDomicileDimensions import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeDomicileDimensions_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeDomicileDimensions

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeDomicileDimensions
    target = DomicileTarget()