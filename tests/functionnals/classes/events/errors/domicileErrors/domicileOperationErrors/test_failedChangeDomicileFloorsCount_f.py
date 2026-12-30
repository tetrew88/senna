"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileOperationErrors.failedChangeDomicileFloorsCount import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeDomicileFloorsCount_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeDomicileFloorsCount

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeDomicileFloorsCount
    target = DomicileTarget()