"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileOperationErrors.failedChangeDomicileDimensions import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeDomicileDimensions_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeDomicileDimensions

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeDomicileDimensions
    target = DomicileTarget()